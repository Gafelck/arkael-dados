# Arkael Dados

Dados públicos do Brasil, explicados para qualquer pessoa entender e usar.

**Acesse:** https://dados.arkael.com.br

## A ideia

O Brasil publica muitos dados, mas boa parte deles chega em arquivos grandes e técnicos, difíceis de abrir e de interpretar. O Arkael Dados transforma esses arquivos em páginas simples: cada estudo parte de uma pergunta, mostra a resposta em mapas e gráficos e explica até onde dá para confiar nos números.

## Os estudos

### Queimata

Fogo e desmatamento no Brasil: https://dados.arkael.com.br/ambiente/

O nome junta "queima" e "mata". Lido em voz alta, também pergunta: que mata está queimando?

- Focos de fogo e mapa de risco do INPE, atualizados todo dia
- Ficha de cada município, com focos de fogo, área queimada e desmatamento
- Previsão de focos de fogo por município, de janeiro a março de 2027
- Histórico do fogo desde 2003 e do desmatamento nos seis biomas
- Relação do fogo com o El Niño e a chuva
- Planilha da previsão para baixar

A previsão foi registrada antes do período começar. O resultado será conferido em abril de 2027 e publicado mesmo se ela errar.

### Diplomapa

https://gafelck.github.io/diplomapa/

- Formados na graduação por curso, estado e ano, de 2009 a 2025
- Perfil de quem se forma
- Cargos e salários ligados à área, em vários cursos

O código do Diplomapa fica em [outro repositório](https://github.com/Gafelck/diplomapa).

### Próximos passos

- Criar um estudo sobre direitos e serviços públicos

## Princípios

- **Fonte à vista:** toda página diz de onde vêm os dados.
- **Limites claros:** o que os números não mostram também é explicado.
- **Linguagem simples:** sem exigir conhecimento técnico.
- **Privacidade:** as páginas deste repositório não coletam dados de quem visita.

## Fontes do Queimata

| Dado | Fonte |
|---|---|
| Focos de fogo | [Programa Queimadas, INPE](https://terrabrasilis.dpi.inpe.br/queimadas/portal/) (satélite AQUA) |
| Risco de fogo | [Programa Queimadas, INPE](https://terrabrasilis.dpi.inpe.br/queimadas/portal/), modelo versão 2.2 |
| Desmatamento | [PRODES, INPE/TerraBrasilis](https://terrabrasilis.dpi.inpe.br/) (CC BY-SA 4.0) |
| Área queimada | [MapBiomas Fogo, Coleção 5.1](https://brasil.mapbiomas.org/downloads/estatisticas/) (CC BY 4.0) |
| El Niño | [Índice RONI, NOAA](https://www.cpc.ncep.noaa.gov/) |
| Chuva | [CHIRPS, Universidade da Califórnia](https://www.chc.ucsb.edu/data/chirps) |
| Municípios | [IBGE](https://www.ibge.gov.br/) |

## Como foi feito

As análises usam Python, PostgreSQL com PostGIS e Power BI. As páginas são feitas em HTML, CSS e JavaScript, sem bibliotecas externas. O desenvolvimento teve apoio de inteligência artificial.

Este repositório guarda as páginas publicadas e os dois programas que atualizam os focos e o mapa de risco todo dia, na pasta `recentes`. Os demais programas de análise e os dados brutos não estão aqui.

## Uso e licença

Os dados e gráficos do Queimata, exceto o mapa de risco de fogo, podem ser reutilizados com crédito ao Arkael Dados e às fontes, nos termos da licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br). O risco de fogo é calculado pelo INPE e aparece aqui com crédito, para uso informativo e sem fins comerciais. A fonte Archivo tem licença própria, em `archivo-licenca.txt`.

## Aviso

Projeto independente, sem vínculo com órgãos do governo. A previsão de fogo serve para informar e planejar, e não é um alerta de emergência. Ao ver fogo, ligue 193.

## Autor

Gabriel Jackson, de Belém do Pará: [github.com/Gafelck](https://github.com/Gafelck)
