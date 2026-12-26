"""Calcula, para cada pixel de uma line art, o instante em que a luz da ideia o desenha.

Uso: python -I tempo_traco.py <linhas.png> <caminho.json> <saida_dir> <nome> [escala]
caminho.json: {"pontos": [[x, y, t], ...] em pixels da imagem, t em segundos,
               "vel": px/s ao longo do traço, "custo_vazio": multiplicador fora do traço,
               "span": duração codificada (s)}
Saídas: <nome>-linhas.png (máscara de luminância do traço), <nome>-tempo.png (instante / span),
        <nome>-faisca.json (pontos densificados para a faísca, t em s).
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

src, cam, out, nome = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
esc = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
cfg = json.loads(cam.read_text(encoding="utf-8"))
out.mkdir(parents=True, exist_ok=True)

img = np.asarray(Image.open(src).convert("L"), dtype=np.float32) / 255.0
H, W = img.shape
tinta = np.clip((1.0 - img - 0.10) / 0.45, 0, 1)  # 0 fundo, 1 traço
Image.fromarray((tinta * 255).astype(np.uint8)).save(out / f"{nome}-linhas.png")

# grade reduzida para o grafo
h, w = int(H * esc), int(W * esc)
tinta8 = Image.fromarray((tinta * 255).astype(np.uint8))
t_small = np.asarray(tinta8.resize((w, h), Image.BILINEAR), dtype=np.float32) / 255
t_small = ndimage.grey_dilation(t_small, size=2)
vel = cfg["vel"] * esc
custo = np.where(t_small > 0.2, 1.0, cfg["custo_vazio"]).astype(np.float32)
idx = np.arange(h * w).reshape(h, w)
rows, cols, wts = [], [], []
for dy, dx, d in [(0, 1, 1.0), (1, 0, 1.0), (1, 1, 1.414), (1, -1, 1.414)]:
    ac = slice(0, w - dx) if dx >= 0 else slice(-dx, w)
    bc = slice(dx, w) if dx >= 0 else slice(0, w + dx)
    a = idx[0:h - dy, ac]
    b = idx[dy:h, bc]
    ca = custo.ravel()[a.ravel()]
    cb = custo.ravel()[b.ravel()]
    wt = d * (ca + cb) / 2 / vel
    rows += [a.ravel(), b.ravel()]
    cols += [b.ravel(), a.ravel()]
    wts += [wt, wt]

# densifica o caminho (Catmull-Rom) e usa cada ponto como semente com seu instante
P = np.array(cfg["pontos"], dtype=np.float64)
dens = []
for i in range(len(P) - 1):
    p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
    for s in np.linspace(0, 1, 24, endpoint=False):
        s2, s3 = s * s, s * s * s
        quad = (2 * p0 - 5 * p1 + 4 * p2 - p3) * s2
        cub = (-p0 + 3 * p1 - 3 * p2 + p3) * s3
        dens.append(0.5 * ((2 * p1) + (-p0 + p2) * s + quad + cub))
dens.append(P[-1])
dens = np.array(dens)
fonte = h * w
for x, y, t in dens:
    j = int(np.clip(round(y * esc), 0, h - 1)) * w + int(np.clip(round(x * esc), 0, w - 1))
    rows.append(np.array([fonte]))
    cols.append(np.array([j]))
    wts.append(np.array([max(t, 1e-4)]))
arestas = (np.concatenate(rows), np.concatenate(cols))
G = coo_matrix((np.concatenate(wts), arestas), shape=(fonte + 1, fonte + 1)).tocsr()
dist = dijkstra(G, directed=True, indices=fonte)[:fonte].reshape(h, w)
dist = np.where(np.isfinite(dist), dist, 1e9)
span = cfg["span"]
v = np.clip(dist / span, 0, 1)
v_full = np.asarray(Image.fromarray((v * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR))
Image.fromarray(v_full).save(out / f"{nome}-tempo.png")
faisca = [[round(x, 1), round(y, 1), round(t, 3)] for x, y, t in dens]
(out / f"{nome}-faisca.json").write_text(json.dumps(faisca), encoding="utf-8")
print(nome, W, H, "tempo max (s):", float(np.percentile(dist[t_small > 0.2], 99)))
