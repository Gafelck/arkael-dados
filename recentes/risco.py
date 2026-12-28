"""Baixa o risco de fogo diário do INPE e grava recentes/risco.png e risco.json.

O risco é calculado pelo INPE. Aqui ele só é recortado, colorido por classe e
resumido por estado. Os pontos são os focos do satélite de referência no mesmo dia.
Precisa de numpy, h5py, pillow e pyproj.
"""
import csv
import datetime as dt
import io
import json
import sys
import tempfile
import urllib.request
from pathlib import Path

import h5py
import numpy as np
from PIL import Image
from pyproj import Transformer

import atualizar

SITE = ("https://dataserver-coids.inpe.br/queimadas/queimadas/riscofogo_meteorologia/"
        "observado/risco_fogo/INPE_FireRiskModel_2.2_FireRisk_{:%Y%m%d}.nc")
AQUI = Path(__file__).resolve().parent
LIMITES = [0.15, 0.40, 0.70, 0.95]   # mínimo, baixo, médio, alto, crítico (INPE)
CORES = ["#D3E4DA", "#FFF0B3", "#FEB24C", "#EA5A2B", "#8A0F2A", "#A9B5AF", "#F2F5F3"]
SEM_CALCULO, FORA = 5, 6


def baixar(dia, destino):
    pedido = urllib.request.Request(
        SITE.format(dia),
        headers={"User-Agent": "ArkaelDados/1.0 (+https://dados.arkael.com.br)"})
    with urllib.request.urlopen(pedido, timeout=300) as resposta:
        destino.write_bytes(resposta.read())


def classificar(arquivo, dia, grade):
    """Classe de risco em cada ponto do mapa e parte da área em cada classe."""
    uf = grade["uf"]
    altura, largura = uf.shape
    k, escala = float(grade["k"]), float(grade["escala"])
    x = float(grade["oeste"]) + (np.arange(largura) + .5) / k / escala
    y = float(grade["norte"]) - (np.arange(altura) + .5) / k / escala
    dentro = uf >= 0
    X, Y = np.meshgrid(x, y)
    lon, lat = Transformer.from_crs(5880, 4674, always_xy=True).transform(X[dentro], Y[dentro])
    with h5py.File(arquivo) as f:
        if f["time"].attrs["units"].decode()[11:21] != dia.isoformat():
            raise ValueError("a data dentro do arquivo não confere")
        glon, glat = f["lon"][:], f["lat"][:]
        passo_x, passo_y = np.diff(glon).mean(), np.diff(glat).mean()
        ix = np.rint((lon - glon[0]) / passo_x).astype(int)
        iy = np.rint((lat - glat[0]) / passo_y).astype(int)
        # As ilhas oceânicas ficam fora da área calculada pelo INPE.
        cobre = (ix >= 0) & (ix < len(glon)) & (iy >= 0) & (iy < len(glat))
        x0, y0 = ix[cobre].min(), iy[cobre].min()
        bruto = f["rf"][0, y0:iy[cobre].max() + 1, x0:ix[cobre].max() + 1]
    v = np.full(len(ix), -999.0)
    v[cobre] = bruto[iy[cobre] - y0, ix[cobre] - x0]
    if v.max() > 1.001:
        raise ValueError("valor de risco acima de 1")
    c = np.digitize(v, LIMITES)
    c[~(v >= 0)] = SEM_CALCULO
    if (c == SEM_CALCULO).mean() > .10:
        raise ValueError("mais de 10% do país sem cálculo")
    area = np.kron(grade["area"], np.ones((10, 10)))[:altura, :largura][dentro]

    def parte(m):
        total = area[m & (c < SEM_CALCULO)].sum()
        return [round(float(100 * area[m & (c == i)].sum() / total), 1) for i in range(5)]
    resumo = {"br": parte(np.ones(len(c), bool)),
              "uf": {str(u): parte(uf[dentro] == i) for i, u in enumerate(grade["ufs"])}}
    imagem = np.full(uf.shape, FORA, np.uint8)
    imagem[dentro] = c
    return imagem, resumo


def pontos(texto, grade):
    """Posição no mapa dos focos do satélite de referência."""
    linhas = [r for r in csv.DictReader(io.StringIO(texto), skipinitialspace=True)
              if r["satelite"].strip() == atualizar.REFERENCIA]
    if not linhas:
        return []
    x, y = Transformer.from_crs(4674, 5880, always_xy=True).transform(
        [float(r["lon"]) for r in linhas], [float(r["lat"]) for r in linhas])
    o, n, e = (float(grade[c]) for c in ("oeste", "norte", "escala"))
    return [[round((a - o) * e, 1), round((n - b) * e, 1)] for a, b in zip(x, y)]


def main(hoje=None, pasta=AQUI):
    hoje = hoje or dt.datetime.now(atualizar.BRASILIA).date()
    grade = np.load(AQUI / "grade.npz")
    saida = pasta / "risco.json"
    antigo = json.loads(saida.read_text(encoding="utf-8")) if saida.exists() else {}
    for atras in range(1, 6):
        dia = hoje - dt.timedelta(days=atras)
        if dia.isoformat() < antigo.get("dia", ""):
            break
        try:
            texto = atualizar.baixar(dia)
            focos = atualizar.resumir(texto, dia)
            if focos is None:
                raise ValueError("arquivo de focos incompleto")
            with tempfile.TemporaryDirectory() as temporaria:
                arquivo = Path(temporaria) / "risco.nc"
                baixar(dia, arquivo)
                imagem, resumo = classificar(arquivo, dia, grade)
        except (OSError, KeyError, ValueError) as erro:
            print(f"ATENÇÃO {dia}: {type(erro).__name__} {erro}")
            continue
        novo = {"dia": dia.isoformat(), "falha": focos["falha"], **resumo,
                "pts": pontos(texto, grade)}
        figura = Image.fromarray(imagem)
        figura.putpalette([int(c[i:i + 2], 16) for c in CORES for i in (1, 3, 5)])
        figura.save(pasta / "risco.png", optimize=True, transparency=FORA)
        saida.write_text(json.dumps(novo, ensure_ascii=False, separators=(",", ":")),
                         encoding="utf-8")
        print(f"Risco de {dia}: {sum(resumo['br'][3:]):.1f}% do país em risco alto ou crítico,"
              f" {len(novo['pts'])} focos no mapa")
        break
    else:
        sys.exit("Nenhum dia com risco e focos completos.")


if __name__ == "__main__":
    main()
