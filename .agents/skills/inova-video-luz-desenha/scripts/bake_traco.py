"""Pré-renderiza a camada "luz que desenha" de um palco como vídeo (linhas acesas sobre preto).

Uso: python -I bake_traco.py <assets_dir> <saida.mp4> <nome> <span> <t0> <t_ini> <t_fim>
     <s_mundo> [pose2 t_troca]
A composição HyperFrames usa o vídeo com mix-blend-mode: screen e cuida de câmera,
faísca e transições.
Determinístico: ruído do traço fervendo com sementes fixas (1..6), trocadas a 12 quadros
por segundo.
"""
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

# FFmpeg fixado em config/pipeline.yaml; INOVA_FFMPEG sobrepõe.
RAIZ = Path(__file__).resolve().parents[4]
FFMPEG_FIXADO = RAIZ / ".tools/ffmpeg-9.0.2-essentials_build/bin/ffmpeg.exe"
FFMPEG = os.environ.get("INOVA_FFMPEG", str(FFMPEG_FIXADO))
FPS, K, FW, UP = 30, 30.0, 0.08, 2
assets, saida, nome = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
span, t0, t_ini, t_fim, s_mundo = (float(a) for a in sys.argv[4:9])
pose2 = sys.argv[9] if len(sys.argv) > 9 else None
t_troca = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0


def carrega(arq, metodo=Image.LANCZOS):
    im = Image.open(assets / arq).convert("L")
    W, H = im.size
    return np.asarray(im.resize((W * UP, H * UP), metodo), dtype=np.float32) / 255.0


tinta1 = carrega(f"{nome}-linhas.png")
H, W = tinta1.shape
v = carrega(f"{nome}-tempo.png", Image.BILINEAR)

# gradiente da marca na diagonal da imagem, como no SVG
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.clip((xx * W + yy * H) / (W * W + H * H), 0, 1)
stops = [
    (0, (0x9F, 0xD3, 0xFF)),
    (0.4, (0x4F, 0xA3, 0xFF)),
    (0.75, (0x14, 0xB5, 0xC4)),
    (1, (0x8F, 0xD4, 0x5A)),
]
cor = np.zeros((H, W, 3), np.float32)
for c in range(3):
    cor[..., c] = np.interp(g, [s[0] for s in stops], [s[1][c] / 255 for s in stops])
del yy, xx, g

sig_glow = 7 / s_mundo * UP
sig_fresh = 5 / s_mundo * UP


def colorida(tinta):
    glow = ndimage.gaussian_filter(tinta, sig_glow)
    a = np.clip(tinta + 0.85 * glow * (1 - tinta), 0, 1)
    return cor * a[..., None]


col1 = colorida(tinta1)
col2 = colorida(carrega(f"{pose2}-linhas.png")) if pose2 else None
branco = np.clip(tinta1 + ndimage.gaussian_filter(tinta1, sig_fresh), 0, 1)

# seis campos de deslocamento suaves (±2 px da imagem original), índices pré-calculados
base = np.arange(H * W, dtype=np.int64).reshape(H, W)
idx = []
for seed in range(1, 7):
    rng = np.random.default_rng(seed)
    h4, w4 = H // 8, W // 8
    n = rng.standard_normal((2, h4, w4)).astype(np.float32)
    n = np.stack([ndimage.gaussian_filter(c, 3) for c in n])
    n = n / (np.abs(n).max() + 1e-6) * 2.0 * UP
    dx = np.asarray(Image.fromarray(n[0]).resize((W, H), Image.BILINEAR))
    dy = np.asarray(Image.fromarray(n[1]).resize((W, H), Image.BILINEAR))
    ys = np.clip(np.round(np.arange(H)[:, None] + dy), 0, H - 1).astype(np.int64)
    xs = np.clip(np.round(np.arange(W)[None, :] + dx), 0, W - 1).astype(np.int64)
    idx.append((ys * W + xs).ravel())
del base

# traço apagado: a cidade antes da luz, azul-acinzentado e fraco
APAG = np.array([0x5A, 0x6E, 0x9E], np.float32) / 255 * 0.42
apag = tinta1[..., None] * APAG
apag8 = (np.clip(apag, 0, 1) * 255 + 0.5).astype(np.uint8)
Image.fromarray(apag8).save(saida.with_name(f"{nome}-apagado.png"))
planos = [col1.reshape(-1, 3), branco.ravel(), v.ravel(), None, apag.reshape(-1, 3)]
if col2 is not None:
    planos[3] = col2.reshape(-1, 3)

n_quadros = int(round((t_fim - t_ini) * FPS))
entrada = ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
codec = ["-c:v", "libx264", "-crf", "16", "-preset", "medium", "-g", "15", "-pix_fmt", "yuv420p"]
# lista de argumentos sem shell; o executável é o FFmpeg fixado do projeto
ff = subprocess.Popen(  # noqa: S603
    [FFMPEG, "-y", "-loglevel", "error", *entrada, *codec, "-movflags", "+faststart", str(saida)],
    stdin=subprocess.PIPE,
)
for q in range(n_quadros):
    t = t_ini + q / FPS
    u = (t - t0) / span
    ix = idx[int(np.floor(t * 12 + 1e-6)) % 6]
    vv = planos[2][ix]
    rev = np.clip(K * (u - vv), 0, 1)
    fre = np.clip(K * (FW - u + vv), 0, 1) * rev
    c = planos[0][ix]
    if col2 is not None:
        m = float(np.clip((t - t_troca) / 0.08, 0, 1))
        if m > 0:
            c = c * (1 - m) + planos[3][ix] * m
    rgb = planos[4][ix] * (1 - rev[:, None]) + c * rev[:, None] + (planos[1][ix] * fre)[:, None]
    ff.stdin.write((np.clip(rgb, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
ff.stdin.close()
ff.wait()
print(nome, W, H, n_quadros, "quadros ->", saida.name)
