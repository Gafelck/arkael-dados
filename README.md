# Arkael Dados

Dados públicos do Brasil, explicados para qualquer pessoa entender e usar.

**Acesse:** https://dados.arkael.com.br

## A ideia

O Brasil publica muitos dados, mas boa parte deles chega em arquivos grandes e técnicos, difíceis de abrir e de interpretar. O Arkael Dados transforma esses arquivos em páginas simples: cada estudo parte de uma pergunta, mostra a resposta em mapas e gráficos e explica até onde dá para confiar nos números.

## Os estudos

### Fogo e desmatamento na Amazônia

https://dados.arkael.com.br/ambiente/

- Previsão de focos de fogo por município, de janeiro a março de 2027
- Histórico do fogo desde 2003 e do desmatamento desde 2008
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

- Levar o estudo de fogo e desmatamento para o Brasil inteiro
- Criar um estudo sobre direitos e serviços públicos

## Princípios

- **Fonte à vista:** toda página diz de onde vêm os dados.
- **Limites claros:** o que os números não mostram também é explicado.
- **Linguagem simples:** sem exigir conhecimento técnico.
- **Privacidade:** as páginas deste repositório não coletam dados de quem visita.

## Fontes do estudo de fogo e desmatamento

| Dado | Fonte |
|---|---|
| Focos de fogo | [Programa Queimadas, INPE](https://terrabrasilis.dpi.inpe.br/queimadas/portal/) (satélite AQUA) |
| Desmatamento | [PRODES, INPE/TerraBrasilis](https://terrabrasilis.dpi.inpe.br/) (CC BY-SA 4.0) |
| El Niño | [Índice RONI, NOAA](https://www.cpc.ncep.noaa.gov/) |
| Chuva | [CHIRPS, Universidade da Califórnia](https://www.chc.ucsb.edu/data/chirps) |
| Municípios | [IBGE](https://www.ibge.gov.br/) |

## Como foi feito

As análises usam Python, PostgreSQL com PostGIS e Power BI. As páginas são feitas em HTML, CSS e JavaScript, sem bibliotecas externas. O desenvolvimento teve apoio de inteligência artificial.

Este repositório guarda só as páginas publicadas. Os programas de análise e os dados brutos não estão aqui.

## Uso e licença

Os dados e gráficos do estudo de fogo e desmatamento podem ser reutilizados com crédito ao Arkael Dados e às fontes, nos termos da licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br). A fonte Archivo tem licença própria, em `archivo-licenca.txt`.

## Aviso

Projeto independente, sem vínculo com órgãos do governo. A previsão de fogo serve para informar e planejar, e não é um alerta de emergência. Ao ver fogo, ligue 193.

## Autor

Gabriel Jackson, de Belém do Pará: [github.com/Gafelck](https://github.com/Gafelck)
