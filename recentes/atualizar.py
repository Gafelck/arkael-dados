"""Baixa os focos diários do INPE, soma por lugar e grava recentes/dados.json.

Roda sozinho no GitHub, uma vez por dia. Usa só a biblioteca padrão do Python.
Guarda apenas totais por dia, estado, bioma e município.
"""
import csv
import datetime as dt
import io
import json
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

SITE = ("https://dataserver-coids.inpe.br/queimadas/queimadas/"
        "focos/csv/diario/Brasil/focos_diario_br_{:%Y%m%d}.csv")
AQUI = Path(__file__).resolve().parent
SAIDA = AQUI / "dados.json"
REFERENCIA = "AQUA_M-T"
JANELA = 30          # dias que o INPE mantém disponíveis
REVER = 3            # dias recentes baixados de novo, caso o INPE corrija
DIAS_MUNICIPIO = 30  # municípios ficam guardados só por este período
BRASILIA = dt.timezone(dt.timedelta(hours=-3))

ESTADOS = {
    "ACRE": "AC", "ALAGOAS": "AL", "AMAZONAS": "AM", "AMAPÁ": "AP", "BAHIA": "BA",
    "CEARÁ": "CE", "DISTRITO FEDERAL": "DF", "ESPÍRITO SANTO": "ES", "GOIÁS": "GO",
    "MARANHÃO": "MA", "MINAS GERAIS": "MG", "MATO GROSSO DO SUL": "MS",
    "MATO GROSSO": "MT", "PARÁ": "PA", "PARAÍBA": "PB", "PERNAMBUCO": "PE",
    "PIAUÍ": "PI", "PARANÁ": "PR", "RIO DE JANEIRO": "RJ", "RIO GRANDE DO NORTE": "RN",
    "RONDÔNIA": "RO", "RORAIMA": "RR", "RIO GRANDE DO SUL": "RS", "SANTA CATARINA": "SC",
    "SERGIPE": "SE", "SÃO PAULO": "SP", "TOCANTINS": "TO",
}
BIOMAS = ["Amazônia", "Cerrado", "Mata Atlântica", "Caatinga", "Pantanal", "Pampa"]


def resumir(texto, dia):
    """Resume um arquivo diário. Devolve None se ele parecer incompleto."""
    focos = Counter()
    municipios = Counter()
    outros = outros_amazonia = 0
    ultima = ""
    for linha in csv.DictReader(io.StringIO(texto), skipinitialspace=True):
        hora = linha["data_hora_gmt"]
        if hora[:10] != dia.isoformat():
            continue
        ultima = max(ultima, hora[11:16])
        bioma = linha["bioma"].strip()
        if linha["satelite"].strip() != REFERENCIA:
            outros += 1
            outros_amazonia += bioma == "Amazônia"
            continue
        uf = ESTADOS[linha["estado"].strip().upper()]
        focos["BR"] += 1
        focos[uf] += 1
        if bioma in BIOMAS:
            focos[bioma] += 1
        if bioma == "Amazônia":
            focos["Amazônia/" + uf] += 1
        municipios[f"{int(linha['municipio_id'])}|{linha['municipio'].strip()}|{uf}"] += 1
    # O satélite de referência passa entre 17h e 21h GMT.
    if ultima < "21:30" or not outros:
        return None
    return {
        "f": dict(sorted(focos.items())),
        # Falha: nenhum foco do satélite de referência, mas outros satélites viram fogo.
        "falha": not focos["BR"],
        "falha_am": not focos["Amazônia"] and outros_amazonia > 0,
        "m": dict(municipios.most_common()),
    }


def baixar(dia):
    pedido = urllib.request.Request(
        SITE.format(dia),
        headers={"User-Agent": "ArkaelDados/1.0 (+https://dados.arkael.com.br)"})
    with urllib.request.urlopen(pedido, timeout=180) as resposta:
        return resposta.read().decode("utf-8")


def ler_pasta(pasta):
    """Para testes: lê os arquivos de uma pasta em vez da internet."""
    def ler(dia):
        arquivo = Path(pasta) / f"focos_diario_br_{dia:%Y%m%d}.csv"
        if not arquivo.exists():
            raise FileNotFoundError(arquivo)
        return arquivo.read_text(encoding="utf-8")
    return ler


def main(buscar=baixar, hoje=None, saida=SAIDA):
    hoje = hoje or dt.datetime.now(BRASILIA).date()
    dados = json.loads(saida.read_text(encoding="utf-8")) if saida.exists() else {"dias": {}}
    dias = dados["dias"]
    antes = json.dumps(dias, sort_keys=True)
    erros = []
    for atras in range(JANELA, 0, -1):
        dia = hoje - dt.timedelta(days=atras)
        if dia.isoformat() in dias and atras > REVER:
            continue
        try:
            resumo = resumir(buscar(dia), dia)
        except (OSError, KeyError, ValueError) as erro:
            erros.append(f"{dia}: {type(erro).__name__} {erro}")
            continue
        if resumo is None:
            erros.append(f"{dia}: arquivo incompleto, fica para a próxima rodada")
            continue
        dias[dia.isoformat()] = resumo
        print(f"{dia}: {resumo['f'].get('BR', 0)} focos"
              + (" (dia sem dado do satélite)" if resumo["falha"] else ""))
    for erro in erros:
        print("ATENÇÃO", erro)
    if not dias:
        sys.exit("Nenhum dia foi lido. Nada foi gravado.")
    ultimo = max(dias)
    limite = (dt.date.fromisoformat(ultimo) - dt.timedelta(days=DIAS_MUNICIPIO)).isoformat()
    for chave, resumo in dias.items():
        if chave <= limite:
            resumo.pop("m", None)
    if json.dumps(dias, sort_keys=True) == antes:
        print("Nada mudou.")
    else:
        dados = {"ultimo": ultimo, "dias": dict(sorted(dias.items()))}
        parcial = saida.with_suffix(".parcial")
        parcial.write_text(json.dumps(dados, ensure_ascii=False, separators=(",", ":")),
                           encoding="utf-8")
        parcial.replace(saida)
        print("Último dia:", ultimo, "| dias guardados:", len(dias))
    # Atraso de mais de 3 dias: termina com erro para o GitHub avisar o dono.
    if (hoje - dt.date.fromisoformat(ultimo)).days > 3:
        sys.exit("Os dados estão atrasados há mais de 3 dias.")


if __name__ == "__main__":
    main()
