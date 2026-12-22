# Instructions for coding agents (Claude Code and Codex)

## Where files live

| What | Where |
|------|-------|
| Code, scripts, text, small assets already tracked | GitHub (`main`) |
| Videos, audio, images, renders, archives not tracked by git | Google Drive, `My Drive/3D Video Genertions/_repo-storage/` |
| Dependencies (`.venv`, `node_modules`, `sculta/`, voice model) | Local only, reinstall when needed |

The Drive account is the project owner's, mounted by Google Drive for desktop.
`drive-manifest.json` lists every file stored in Drive, with size and SHA-256.
Drive mirrors the repo's folder layout, so files can also be opened there directly.

## Commands

```
python tools/drive_store.py status
python tools/drive_store.py fetch Pishach/Part3
python tools/drive_store.py push Pishach/Part3
python tools/drive_store.py prune Pishach/Part3
```

## Rules

1. **Missing media file?** Look in `drive-manifest.json` and `fetch` only the files or
   folder the task needs. Do not re-render something that is already stored, and do not
   fetch everything.
2. **After creating or changing media**, `push` it, then commit `drive-manifest.json`.
3. **Freeing disk space**, in this order:
   - `push` the folder.
   - Confirm the files are in the cloud, not only in Drive's local cache: check name and
     size with a Google Drive connector, or ask the user to check drive.google.com.
   - Run `prune` without flags and show the user what would be removed.
   - Run `prune ... --cloud-verified` only after the user agrees.
4. Never delete local media any other way, and never delete or overwrite files in Drive
   by hand. Never add heavy media to git.
5. Before pulling or pushing code, sync with GitHub so `drive-manifest.json` is current.
   If it conflicts, keep the entries from both sides.
6. If Drive is not found, ask the user to start Google Drive for desktop and sign in
   (agents must not enter passwords). `PROJECT_DRIVE_DIR` can point to the project
   folder if it is mounted elsewhere. A sandboxed agent may need permission to read and
   write the Drive letter.
