"""Set up the two 10 s (testes_linha.py) tests: join the groups of each test, put the legend IN THE STAR
REFERENCE and synthesized sound (nothing from TTS: the narration is only caption until there is the author's voice).

Style reference caption (measured in the ruler, skills/camera-e-light/references): round and thick, yellow letter
(~#d6be14), dark outline and short shadow, 2 to 4 words at a time, centered, at ~79% of the height. It is different from
Levi pilot dark box (66%): here the target is the reference.

Passage between night and morning of the Popsicle: camera whip (the aim rises at the end of the night and descends from the sky at the beginning
in the morning, testes_filme.CHICOTE_*) with a blur of motion and a breath; no flash or fade (rule E7).
Finishing of each frame: depth blur by masks (render_tripo/tests/<group>/masker/, ruler E5),
Light brightness (E4), light grain (E10) and the legend in Future Bold with hard shadow (E8).

    python3 testes_montar.py [picole
Output: ../tests/<test>/video/test_<test>.mp4
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI.parent / "kit"))
sys.path.insert(0, str(AQUI))
import som as SOM  # noqa: E402
import testes_linha as TL  # noqa: E402

FPS = 24
FONTE = "/System/Library/Fonts/Supplemental/Futura.ttc"     # Future Bold (index 2): geometric, "a" of a floor
FONTE_INDICE = 2
AMARELO = (214, 190, 20, 255)
CONTORNO = (26, 20, 10, 255)
SOMBRA = (18, 14, 8, 255)
LEG_Y = 0.80
LEG_LARG = 0.86
TRACKING = -0.03            # space between letters (body fraction)
ESPACO = 0.22               # space between words (body fraction): tight as in reference


def fonte(tam):
    return ImageFont.truetype(FONTE, tam, index=FONTE_INDICE)


def _largura(txt, f, tam):
    """Line width with tracking and tight space (designed letter to letter)."""
    total = 0.0
    for k, palavra in enumerate(txt.split()):
        if k:
            total += ESPACO * tam
        for ch in palavra:
            total += f.getlength(ch) + TRACKING * tam
        total -= TRACKING * tam
    return total


def _quebrar(txt, f, larg, tam):
    palavras, linhas, atual = txt.split(), [], ""
    for p in palavras:
        t = (atual + " " + p).strip()
        if _largura(t, f, tam) <= larg or not atual:
            atual = t
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def _escrever(d, x0, y, txt, f, tam, cor, contorno, esp):
    x = x0
    for k, palavra in enumerate(txt.split()):
        if k:
            x += ESPACO * tam
        for ch in palavra:
            d.text((x, y), ch, font=f, fill=cor, anchor="ls", stroke_width=esp, stroke_fill=contorno)
            x += f.getlength(ch) + TRACKING * tam


def legenda(im, txt, idade):
    """Reference caption (Regua E8): Future Yellow Bold, dark outline of ~5 px and short hard shadow (without
    blur), 2-4 words, the 80% of height. `idade` = frames since the piece entered: the first 2 grow from
    92% to 100% (the jump of the reference)."""
    w, h = im.size
    esc = min(1.0, 0.92 + 0.04 * idade)
    tam = int(h * 0.037 * esc)            # (measured: the high reference box has ~45 px to 1080)
    f = fonte(tam)
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    linhas = _quebrar(txt, f, w * LEG_LARG, tam)
    lh = int(h * 0.043 * esc)
    esp = max(3, int(round(w * 0.0037)))            # ~4 px to 1080
    sb = max(2, int(round(w * 0.0042)))             # ~4-5 px shadow down and to the right
    base0 = h * LEG_Y - lh * len(linhas) / 2 + lh * 0.78
    for i, ln in enumerate(linhas):
        x0 = (w - _largura(ln, f, tam)) / 2
        y = base0 + lh * i
        _escrever(d, x0 + sb, y + sb, ln, f, tam, SOMBRA, SOMBRA, esp)
    for i, ln in enumerate(linhas):
        x0 = (w - _largura(ln, f, tam)) / 2
        y = base0 + lh * i
        _escrever(d, x0, y, ln, f, tam, AMARELO, CONTORNO, esp)
    return Image.alpha_composite(im, camada)


# ---------------------------------------------------------------- finishing of the frame (rule E4, E5, E7, E10)
def brilho(arr, limiar=0.78, raio=40, forca=0.35):
    """Brightness of the lights (window, moon, door on): what passes from `limiar` (light) is blurry and added in mode
    screen. (v4: by the average of the RGB the peach window was in 0,77 and nothing lit; by the luminance it gives 0,80.)"""
    lum = (0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]) / 255.0
    m = np.clip((lum - limiar) / (1 - limiar), 0, 1)[..., None] * arr
    k = int(raio * arr.shape[1] / 1080) | 1
    b = cv2.GaussianBlur(m.astype(np.float32), (0, 0), k / 2.0) * forca
    return 255 - (255 - arr) * (255 - b) / 255


def borrao_vertical(arr, px):
    """CHOICE MOVEMENT SIGN (READ E7): Average of copies displaced vertically, `px` to 1080 wide."""
    n = max(2, int(px * arr.shape[1] / 1080))
    return cv2.blur(arr.astype(np.float32), (1, n), borderType=cv2.BORDER_REFLECT)   # continuous (12 copies = steps)


def desfoque(arr, masc, modo, raio):
    """Deep focus by mask (Regua E5; Eevee blur does not blur the Freestyle dash).
    "bottom" mode: clear what is in the mask (dilated to take the contour), the blurry rest without leaking the color of
    who is in front; "front" mode: the mask (who is glued to the lens) blurs and spreads over the bottom."""
    r = max(1.0, raio * arr.shape[1] / 1080)
    m = (masc > 127).astype(np.uint8)
    if modo == "fundo":
        m = cv2.dilate(m, np.ones((7, 7), np.uint8))
        fora = (1 - m).astype(np.float32)[..., None]
        num = cv2.GaussianBlur(arr * fora, (0, 0), r)
        den = cv2.GaussianBlur(fora[..., 0], (0, 0), r)[..., None]
        fundo = num / np.maximum(den, 1e-3)
        a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)[..., None]
        return arr * a + fundo * (1 - a)
    dentro = cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(np.float32)   # shots the contour and the tips
    num = cv2.GaussianBlur(arr * dentro[..., None], (0, 0), r)
    den = cv2.GaussianBlur(dentro, (0, 0), r)[..., None]
    frente = num / np.maximum(den, 1e-3)
    a = np.clip(den * 1.6, 0, 1)
    return arr * (1 - a) + frente * a


def filete(arr, luz, cor=(224, 96, 62), largura=5, forca=0.85):
    """Reddish orange fillet on the edge of the light spot (Red E3), on the lit side, drawn by the light mask
    (testes_filme "light"): only where the edge is shadow projected (not in object corner, which already has trace, nor around
    character, window or sky, which are in holdout)."""
    a = luz[..., 3] > 127
    aceso = (luz[..., 0] > 127) & a
    k = max(3, int(largura * arr.shape[1] / 1080)) | 1
    nucleo = cv2.erode(aceso.astype(np.uint8), np.ones((k, k), np.uint8)) > 0
    banda = aceso & ~nucleo
    banda &= cv2.erode(a.astype(np.uint8), np.ones((k + 2, k + 2), np.uint8)) > 0
    lum = arr.mean(2)
    tinta = cv2.dilate((lum < 70).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    banda &= ~tinta
    m = cv2.GaussianBlur(banda.astype(np.float32), (0, 0), 0.8)[..., None] * forca
    return arr * (1 - m) + np.array(cor, np.float32) * m


def grao(arr, q, sigma=3.0):
    rng = np.random.default_rng(1000 + q)
    g = rng.normal(0, sigma, arr.shape[:2]).astype(np.float32)[..., None]
    return arr + g


def legendar(teste, saida):
    saida.mkdir(parents=True, exist_ok=True)
    for f in saida.glob("q*.png"):
        f.unlink()
    k = 0
    for gi, g in enumerate(TL.TESTES[teste]["grupos"]):
        G = TL.GRUPOS[g]
        pasta = AQUI / "render_tripo" / "testes" / g
        dof = {q: (modo, raio) for (a, b, modo, raio) in G.get("desfoque", []) for q in range(a, b)}
        for q in range(G["n"]):
            arr = np.asarray(Image.open(pasta / f"q{q:03d}.png").convert("RGB")).astype(np.float32)
            lp = pasta / "luz" / f"l{q:03d}.png"
            if lp.exists():
                lz = np.asarray(Image.open(lp).convert("RGBA"))
                if lz.shape[:2] != arr.shape[:2]:
                    lz = cv2.resize(lz, (arr.shape[1], arr.shape[0]), interpolation=cv2.INTER_NEAREST)
                arr = filete(arr, lz)
            if q in dof:
                mp = pasta / "mascara" / f"m{q:03d}.png"
                if mp.exists():
                    mk = np.asarray(Image.open(mp).convert("RGBA"))[..., 3]
                    if mk.shape != arr.shape[:2]:
                        mk = cv2.resize(mk, (arr.shape[1], arr.shape[0]))
                    arr = desfoque(arr, mk, *dof[q])
            if q in G.get("borrao", {}):
                arr = borrao_vertical(arr, G["borrao"][q])
            arr = brilho(arr)
            arr = grao(arr, k)
            im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
            for a0, b0, txt in G["legendas"]:
                if a0 <= q < b0:
                    im = legenda(im, txt, q - a0)
            im.convert("RGB").save(saida / f"q{k:03d}.png")
            k += 1
    cart = TL.TESTES[teste].get("cartela")
    if cart:
        nome, anos, nq = cart
        wh = Image.open(saida / "q000.png").size
        for i in range(nq):
            cartela_quadro(i, nome, anos, wh, k).save(saida / f"q{k:03d}.png")
            k += 1
    print(f"[montar] {teste}: {k} subtitled frames ({k / FPS:.1f} s)")
    return k


AZUL_JEANS = np.array([70, 100, 138], np.float32)


def cartela_quadro(i, nome, anos, wh, k):
    """(06/12) The coded closing (the same as the AI microwave): blue-jeans background with vignette and grain, the name in
    yellow (the letter of the legend, larger) and the years below; the text enters the picture 4 with the jump of the legend."""
    W, H = wh
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.47) / (H * 0.75)) ** 2)
    arr = AZUL_JEANS[None, None, :] * (1.06 - 0.32 * np.clip(r, 0, 1) ** 2)[..., None]
    arr = np.clip(grao(arr, 9000 + k), 0, 255).astype(np.uint8)
    im = Image.fromarray(arr).convert("RGBA")
    idade = i - 4
    if idade < 0:
        return im.convert("RGB")
    esc = min(1.0, 0.92 + 0.04 * idade)
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    for txt, tam_rel, y_rel in ((nome, 0.062, 0.475), (anos, 0.036, 0.545)):
        tam = int(H * tam_rel * esc)
        f = fonte(tam)
        esp = max(3, int(round(W * 0.0037 * tam_rel / 0.037)))
        sb = max(2, int(round(W * 0.0042 * tam_rel / 0.037)))
        x0 = (W - _largura(txt, f, tam)) / 2
        y = H * y_rel
        _escrever(d, x0 + sb, y + sb, txt, f, tam, SOMBRA, SOMBRA, esp)
        _escrever(d, x0, y, txt, f, tam, AMARELO, CONTORNO, esp)
    return Image.alpha_composite(im, camada).convert("RGB")


# ---------------------------------------------------------------- synthesized sounds (nothing recorded, no voice)
def grilos(dur, seed=0):
    rng = np.random.default_rng(seed)
    t = SOM._t(dur)
    out = np.zeros_like(t)
    for k in range(int(dur * 2.2)):
        t0 = rng.uniform(0, dur - 0.3)
        f0 = rng.uniform(3800, 4600)
        i0 = int(t0 * SOM.SR)
        n = int(0.22 * SOM.SR)
        tt = np.arange(n) / SOM.SR
        trem = (np.sin(2 * np.pi * 28 * tt) > 0).astype(float)
        out[i0:i0 + n] += np.sin(2 * np.pi * f0 * tt) * trem * np.exp(-tt / 0.12)[: n] * 0.4
    return SOM._norm(out)


def tilintar(seed=0):
    """The toothpick hitting the glass: a short, sharp tlim."""
    return SOM._norm(SOM.moeda(seed, 3200) * 0.6)


def geada(dur, seed=0):
    """The frost rising in the glass: a thin, cold squeak that grows."""
    t = SOM._t(dur)
    n = SOM._banda(SOM.ruido(dur, seed), 5000, 11000) * np.clip(t / dur, 0, 1) ** 1.5
    return SOM._norm(n)


def gelo(seed=0):
    """The Popsicle coming out of the glass: the dry snap of the ice taking off."""
    d = 0.25
    t = SOM._t(d)
    estalo = SOM._banda(SOM.ruido(d, seed), 900, 7000) * np.exp(-t / 0.02)
    tc = SOM.toc(seed) * 0.4
    n = max(len(estalo), len(tc))
    return SOM._norm(np.pad(estalo, (0, n - len(estalo))) + np.pad(tc, (0, n - len(tc))))


def chicote(seed=0):
    """The camera whip: a short blow rising (noise with the filter rising), 0,35 s."""
    d = 0.35
    t = SOM._t(d)
    n = SOM.ruido(d, seed)
    partes = []
    for i, (f0, f1) in enumerate(((300, 900), (600, 1800), (1200, 3600), (2400, 7000))):
        seg = slice(int(len(t) * i / 4), int(len(t) * (i + 1) / 4))
        partes.append(SOM._banda(n[seg], f0, f1))
    w = np.concatenate(partes)
    env = np.sin(np.pi * np.clip(t[: len(w)] / d, 0, 1)) ** 1.5
    return SOM._norm(w * env)


def pegajoso(seed=0):
    d = 0.4
    t = SOM._t(d)
    return SOM._norm(SOM._banda(SOM.ruido(d, seed), 150, 900) * np.clip(t / 0.05, 0, 1) * np.exp(-t / 0.14))


def papel(seed=0):
    d = 0.5
    t = SOM._t(d)
    rng = np.random.default_rng(seed)
    env = np.zeros_like(t)
    for k in range(9):
        i = int(rng.uniform(0, 0.42) * SOM.SR)
        n = int(0.03 * SOM.SR)
        env[i:i + n] += np.exp(-np.arange(n) / (0.008 * SOM.SR))
    return SOM._norm(SOM._banda(SOM.ruido(d, seed), 1500, 9000) * env)


def pipocas(dur, seed=0):
    """The bursts: the burst that accelerates and then it scurries."""
    rng = np.random.default_rng(seed)
    t = SOM._t(dur)
    out = np.zeros_like(t)
    n = 48
    for k in range(n):
        u = rng.beta(1.6, 2.4)
        i = int(u * (dur - 0.1) * SOM.SR)
        p = SOM.toc(seed + k) * rng.uniform(0.5, 1.0)
        p = SOM._banda(p, 500, 7000) if len(p) > 50 else p
        out[i:i + len(p)] += p[: len(out) - i]
    return SOM._norm(out)


def acorde(dur=2.4, seed=0):
    """The chord of the card: C major open, soft attack and long tail (stutter piano)."""
    t = SOM._t(dur)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / (1.1 - 0.15 * k))
            for k, (f, a) in enumerate([(130.8, 0.8), (196.0, 0.6), (261.6, 0.5), (329.6, 0.35), (392.0, 0.25)]))
    env = np.clip(t / 0.02, 0, 1)
    return SOM._norm(x * env)


def mixar(teste, wav, n):
    dur = n / FPS
    mx = SOM.Mixagem(dur + 1)
    off = 0
    for g in TL.TESTES[teste]["grupos"]:
        G = TL.GRUPOS[g]
        for ev in G["sons"]:
            tipo = ev[0]
            t0 = (off + ev[1]) / FPS
            if tipo == "noite":
                mx.por(t0, grilos((ev[2] - ev[1]) / FPS, 2), -30)
            elif tipo == "mexer":
                for q in range(ev[1], ev[2], 7):
                    mx.por((off + q) / FPS, tilintar(q), -24)
            elif tipo == "geada":
                mx.por(t0, geada((ev[2] - ev[1]) / FPS, 4), -30)
            elif tipo == "manha":
                mx.por(t0, SOM.passaros((ev[2] - ev[1]) / FPS, 3), -27)
            elif tipo == "gelo":
                mx.por(t0, gelo(5), -18)
            elif tipo == "sorriso":
                mx.por(t0, SOM.brilho_som(6), -24)
            elif tipo == "zumbido":
                mx.por(t0, SOM.zumbido((ev[2] - ev[1]) / FPS, 7), -29)
            elif tipo == "chicote":
                mx.por(t0, chicote(11), -20)
            elif tipo == "pegajoso":
                mx.por(t0, pegajoso(8), -21)
            elif tipo == "papel":
                mx.por(t0, papel(9), -22)
            elif tipo == "pipocas":
                mx.por(t0, pipocas((ev[2] - ev[1]) / FPS, 10), -15)
            elif tipo == "pousa":                    # (v8) the glass touching the rail
                mx.por(t0, tilintar(3), -20)
            elif tipo == "alavanca":                 # (v8) the lever snap by turning on the machine
                mx.por(t0, SOM._norm(SOM._banda(SOM.toc(12), 150, 3500)), -14)
            elif tipo == "mordida":                  # (06/12) the bite on the ice: a short, dry snap
                mx.por(t0, gelo(14), -22)
        off += G["n"]
    cart = TL.TESTES[teste].get("cartela")
    if cart:
        mx.por(off / FPS + 0.05, acorde(), -19)
    mx.salvar(wav, dur)


def juntar(so_video, wav, final, alvo=-16.0):
    """Final sound in -16 LUFS and peak of -1,5 dBTP in both tests (v3: the popsicle was coming out in -23,5 and the micro in -20,9;
    the gain only by the peak left the two unequals)."""
    pre = "acompressor=threshold=-22dB:ratio=3.5:attack=4:release=150"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af",
                        pre + f",loudnorm=I={alvo}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr, re.S).group(0))
    filtro = (pre + f",loudnorm=I={alvo}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(so_video), "-i", str(wav), "-c:v", "copy", "-af",
                    filtro, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final)], check=True)
    r2 = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null",
                         "-"], capture_output=True, text=True)
    m2 = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r2.stderr, re.S).group(0))
    print(f"[montar] som: {float(m['input_i']):.1f} LUFS measured -> {float(m2['input_i']):.1f} LUFS, peak "
          f"{float(m2['input_tp']):.1f} dBTP")


def main(teste):
    saida = AQUI / "render_tripo" / "testes" / f"{teste}_montagem"
    n = legendar(teste, saida)
    so_video = saida.parent / f"{teste}_sem_som.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(saida / "q%03d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "21", "-preset", "slow", "-tune", "grain",
                    str(so_video)], check=True)                 # (crf 17 with grain gave ~60 MB on 10 s)
    wav = saida.parent / f"{teste}_som.wav"
    mixar(teste, wav, n)
    final = saida.parent / f"teste_{teste}.mp4"
    juntar(so_video, wav, final)
    destino = AQUI.parent / "testes" / teste / "video" / f"teste_{teste}.mp4"
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(final, destino)
    print(f"[montar] {destino}")


if __name__ == "__main__":
    for t in (sys.argv[1:] or list(TL.TESTES)):
        main(t)
