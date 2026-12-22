"""Keep heavy files in Google Drive instead of the local disk.

Works through the Google Drive for desktop mount, so Claude Code and Codex use
the same commands. drive-manifest.json (committed to git) records what is stored.

  python tools/drive_store.py status
  python tools/drive_store.py push  [PATH ...]
  python tools/drive_store.py fetch PATH ...        (use . for everything)
  python tools/drive_store.py prune PATH ... [--cloud-verified]
"""
import argparse
import hashlib
import json
import os
import shutil
import string
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MANIFEST_NAME = "drive-manifest.json"
PROJECT_FOLDER = "3D Video Genertions"  # spelled as it is in Drive
STORE_FOLDER = "_repo-storage"
HEAVY = {".mp4", ".mov", ".webm", ".wav", ".mp3", ".m4a", ".jpg", ".jpeg", ".png",
         ".npy", ".npz", ".pkl", ".zip", ".blend", ".glb", ".pdf"}
# Dependencies, clones and links: all can be recreated, so they are never stored.
SKIP_TOP = {".git", ".venv", ".tools", ".agents", "node_modules", "sculta", "voice"}
MIN_FREE_BYTES = 3 * 1024**3  # Drive caches uploads on the system drive
CHUNK = 1024 * 1024


def drive_root() -> Path:
    override = os.environ.get("PROJECT_DRIVE_DIR")
    if override:
        root = Path(override)
        if not root.is_dir():
            sys.exit(f"PROJECT_DRIVE_DIR does not exist: {root}")
        return root / STORE_FOLDER
    for letter in string.ascii_uppercase:
        folder = Path(f"{letter}:/My Drive/{PROJECT_FOLDER}")
        if folder.is_dir():
            return folder / STORE_FOLDER
    sys.exit(f"'My Drive/{PROJECT_FOLDER}' not found. Start Google Drive for desktop "
             "and sign in to the project account, or set PROJECT_DRIVE_DIR.")


def load_manifest() -> dict:
    path = REPO / MANIFEST_NAME
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save_manifest(manifest: dict) -> None:
    temp = REPO / (MANIFEST_NAME + ".tmp")
    text = json.dumps(dict(sorted(manifest.items())), indent=1, ensure_ascii=False)
    temp.write_text(text + "\n", encoding="utf-8")
    temp.replace(REPO / MANIFEST_NAME)


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(CHUNK):
            hasher.update(block)
    return hasher.hexdigest()


def tracked_files() -> set:
    result = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, capture_output=True, check=True)
    return set(result.stdout.decode("utf-8").split("\0"))


def selected(rel: str, targets: list) -> bool:
    if not targets:
        return True
    wanted = [t.replace("\\", "/").strip("/") for t in targets]
    return any(w in (".", "") or rel == w or rel.startswith(w + "/") for w in wanted)


def heavy_files(targets: list) -> list:
    """Heavy files that git does not already hold."""
    tracked = tracked_files()
    found = []
    for folder, dirs, files in os.walk(REPO):
        if Path(folder) == REPO:
            dirs[:] = [d for d in dirs if d not in SKIP_TOP]
        dirs[:] = [d for d in dirs if d not in ("node_modules", "__pycache__")]
        for name in files:
            path = Path(folder) / name
            rel = path.relative_to(REPO).as_posix()
            if path.suffix.lower() in HEAVY and rel not in tracked and selected(rel, targets):
                found.append(rel)
    return sorted(found)


def is_current(rel: str, entry: dict) -> bool:
    stat = (REPO / rel).stat()
    return entry["size"] == stat.st_size and entry["mtime"] == int(stat.st_mtime)


def push(targets: list) -> None:
    store, manifest = drive_root(), load_manifest()
    failed = []
    for rel in heavy_files(targets):
        source, destination = REPO / rel, store / rel
        if rel in manifest and is_current(rel, manifest[rel]) and destination.exists():
            continue
        stat = source.stat()
        if shutil.disk_usage(Path.home()).free - stat.st_size < MIN_FREE_BYTES:
            sys.exit("Stopped: system drive is low on space. Let Drive finish uploading "
                     "(or move its cache to another disk), then run push again.")
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            checksum = digest(source)
            if digest(destination) != checksum:
                raise OSError("copy does not match the original")
        except OSError as error:
            failed.append(f"{rel}: {error}")
            continue
        entry = {"size": stat.st_size, "mtime": int(stat.st_mtime), "sha256": checksum}
        manifest = {**manifest, rel: entry}
        save_manifest(manifest)
        print(f"stored {rel}")
    if failed:
        sys.exit("Failed:\n" + "\n".join(failed))


def fetch(targets: list) -> None:
    store, manifest = drive_root(), load_manifest()
    wanted = [rel for rel in manifest if selected(rel, targets)]
    if not wanted:
        sys.exit("Nothing in the manifest matches.")
    failed = []
    for rel in wanted:
        local, entry = REPO / rel, manifest[rel]
        if local.exists():
            if digest(local) != entry["sha256"]:
                failed.append(f"{rel}: local file differs, left as it is")
            continue
        partial = local.with_name(local.name + ".part")
        try:
            local.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(store / rel, partial)
            if digest(partial) != entry["sha256"]:
                partial.unlink()
                raise OSError("Drive copy does not match the manifest")
            partial.replace(local)
            os.utime(local, (entry["mtime"], entry["mtime"]))
        except OSError as error:
            failed.append(f"{rel}: {error}")
            continue
        print(f"fetched {rel}")
    if failed:
        sys.exit("Failed:\n" + "\n".join(failed))


def prune(targets: list, cloud_verified: bool) -> None:
    store, manifest = drive_root(), load_manifest()
    removable = []
    for rel, entry in manifest.items():
        local, remote = REPO / rel, store / rel
        if (selected(rel, targets) and local.exists() and remote.exists()
                and remote.stat().st_size == entry["size"] and digest(local) == entry["sha256"]):
            removable.append(rel)
    size = sum(manifest[rel]["size"] for rel in removable)
    for rel in removable:
        if cloud_verified:
            (REPO / rel).unlink()
        print(("removed " if cloud_verified else "would remove ") + rel)
    print(f"{len(removable)} files, {size / 1e9:.2f} GB")
    if not cloud_verified:
        print("Nothing deleted. Confirm the files are on drive.google.com, "
              "then repeat with --cloud-verified.")


def status() -> None:
    manifest = load_manifest()
    local = heavy_files([])
    pending = [r for r in local if r not in manifest or not is_current(r, manifest[r])]
    offloaded = [r for r in manifest if not (REPO / r).exists()]
    pending_size = sum((REPO / r).stat().st_size for r in pending)
    print(f"stored in manifest: {len(manifest)}")
    print(f"only in Drive:      {len(offloaded)}")
    print(f"not yet stored:     {len(pending)} ({pending_size / 1e9:.2f} GB)")


def main() -> None:
    # Some filenames hold emoji, which the Windows console encoding cannot print.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["status", "push", "fetch", "prune"])
    parser.add_argument("paths", nargs="*", help="repo-relative files or folders")
    parser.add_argument("--cloud-verified", action="store_true")
    args = parser.parse_args()
    if args.command in ("fetch", "prune") and not args.paths:
        parser.error(f"{args.command} needs at least one path (use . for everything)")
    if args.command == "status":
        status()
    elif args.command == "push":
        push(args.paths)
    elif args.command == "fetch":
        fetch(args.paths)
    else:
        prune(args.paths, args.cloud_verified)


if __name__ == "__main__":
    main()
