#!/usr/bin/env python3
"""Desenhos de contorno (para pintar) do Caderno de atividades Enawenê-Nawê.

Lê static/atividades/caderno/caderno-dados.js (gerado por gerar_dados.py) e, para cada desenho,
transforma a imagem colorida de atividades/img/ (aquarela .jpg ou desenho provisório .svg) num contorno
preto em fundo branco: static/atividades/caderno/contornos/<palavra>.png.
Mesmo método da Plataforma Boe Eno Moto (scripts/atividades/gerar_caderno.py de lá).

Uso: python3 scripts/atividades/gerar_contornos.py
Precisa de: opencv-python-headless, numpy, cairosvg.
"""
import io
import json
import re
from pathlib import Path

import cairosvg
import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
ATIV = RAIZ / "static" / "atividades"


def desenhos():
    s = (ATIV / "caderno" / "caderno-dados.js").read_text(encoding="utf-8")
    m = re.search(r"window\.CADERNO_DESENHOS = (\[.*?\]);\n", s, re.S)
    return json.loads(m.group(1))


def le(src):
    if src.suffix == ".svg":
        png = cairosvg.svg2png(url=str(src), output_width=800, background_color="white")
        return cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR), True
    return cv2.imread(str(src)), False


def contorno(src, dst, tam=900):
    im, objeto = le(src)
    h, w = im.shape[:2]
    s = tam / max(h, w)
    im = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    d = cv2.divide(g, cv2.GaussianBlur(g, (0, 0), 9), scale=255)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)
    if objeto:
        bordas = cv2.Canny(cv2.GaussianBlur(lab, (0, 0), 1.5), 25, 60)
        linha = (d < 185).astype(np.uint8) * 255
    else:
        bordas = cv2.Canny(cv2.GaussianBlur(lab, (0, 0), 2.2), 30, 70)
        linha = (d < 205).astype(np.uint8) * 255
    linha = cv2.bitwise_or(linha, bordas)
    n, rot, est, _ = cv2.connectedComponentsWithStats(linha, 8)
    manter = np.isin(rot, [i for i in range(1, n) if est[i, 4] >= 40])
    traco = cv2.dilate((manter * 255).astype(np.uint8), np.ones((3, 3) if objeto else (2, 2), np.uint8))
    ys, xs = np.where(traco > 0)
    m = 30
    traco = traco[max(0, ys.min() - m):ys.max() + m, max(0, xs.min() - m):xs.max() + m]
    out = cv2.GaussianBlur(255 - traco, (0, 0), 0.7)
    out = (out // 32 * 32 + (out >= 224) * 31).astype(np.uint8)  # poucos tons de cinza: arquivo menor
    cv2.imwrite(str(dst), out, [cv2.IMWRITE_PNG_COMPRESSION, 9])


def main():
    pasta = ATIV / "caderno" / "contornos"
    pasta.mkdir(parents=True, exist_ok=True)
    ds = desenhos()
    for x in ds:
        contorno(ATIV / x["cor"], ATIV / x["contorno"])
    print(len(ds), "contornos em", pasta.relative_to(RAIZ))


if __name__ == "__main__":
    main()
