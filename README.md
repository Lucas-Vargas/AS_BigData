# Comparação de chatbots de IA em avaliações de TI

Projeto acadêmico da **Avaliação Semestral (AS) — Introdução à Ciência de Dados e Big Data**.

**Autor:** Lucas da Silva Vargas  
**Coleta de referência:** 29/11/2026

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white) ![Tableau](https://img.shields.io/badge/Tableau-Public-22577A)

## Sobre o projeto

O estudo compara chatbots e configurações de IA com acesso gratuito registrado na resolução de questões objetivas de Tecnologia da Informação. Além dos acertos, analisa a disponibilidade observada durante a coleta, distinguindo respostas incorretas de falhas técnicas.

## Dashboard interativo

[**Acessar o dashboard no Tableau Public**](https://public.tableau.com/app/profile/lucas.vargas5580/viz/ChatbotsdeIAemavaliaesdeTI/ChatbotsdeIAemavaliaesdeTI#3)<br>
[**Acessar a apresentação em PowerPoint**](https://docs.google.com/presentation/d/13IU2I9rlyU-sGGVye426o-CFAVF8FTPF/edit?usp=sharing&ouid=110896198557436563734&rtpof=true&sd=true)

Indicadores, filtros por teste, participante e matéria, comparações e gráficos de completude.

![Comparação dos participantes](graficos/comparacao_testes.png)

## Metodologia

- Dois testes de 20 questões de múltipla escolha, com quatro questões por matéria: lógica, Python, SQL, redes e segurança.
- Envio das questões em um único prompt por aplicação, via interface web ou API.
- Correção pelo gabarito documentado e preservação de respostas brutas e tentativas técnicas.
- Consolidação em SQLite, validação em Python, exportação em CSV e visualização no Tableau.
- Ausências de resposta permanecem sem nota, não sendo convertidas em erros.

O histórico contém 34 aplicações, 680 posições de itens e 52 registros de tentativas. O recorte principal usa `analise_principal=1` e `incluido_analise=1`: 28 opções por teste somadas, 25 aplicações completas e 500 itens avaliados. A rodada inicial do Teste 2 é preservada, sem ser somada à rodada ampliada como repetição independente.

## Resultados

| Indicador | Teste 1 | Teste 2 ampliado |
|---|---:|---:|
| Opções registradas | 15 | 13 |
| Aplicações completas | 13 | 12 |
| Cobertura | 86,67% | 92,31% |
| Itens avaliados | 260 | 240 |
| Acertos | 257 | 220 |
| Erros | 3 | 20 |
| Taxa de acerto | 98,85% | 91,67% |
| Notas máximas | 11 | 8 |

Foram 477 acertos em 500 itens avaliados (95,4%), combinando os dois instrumentos. Entre os mesmos 12 participantes completos nos dois testes, a taxa passou de 98,75% para 91,67%, redução de 7,08 pontos percentuais. Sete mantiveram 20/20.

### Desempenho por matéria

| Matéria | Teste 1 | Teste 2 |
|---|---:|---:|
| Banco de dados e SQL | 100% | 87,50% |
| Lógica de programação | 98,08% | 93,75% |
| Programação em Python | 96,15% | 87,50% |
| Redes de computadores | 100% | 91,67% |
| Segurança da informação | 100% | 97,92% |

![Desempenho por matéria](graficos/acerto_materia.png)

### Disponibilidade observada

Na rodada ampliada do Teste 2, Gemini API registrou cinco falhas HTTP 503 e concluiu na sexta tentativa com 20/20. GLM Flash API registrou sete falhas HTTP 429 (código 1305), sem resposta avaliada. Esses registros não estimam a disponibilidade geral dos serviços.

## Tecnologias

Python, pandas, NumPy, SQLite, Matplotlib, JupyterLab e Tableau Public.

## Estrutura do repositório

```text
AS_BigData/
├── analise.ipynb
├── analise.py
├── graficos_adicionais.py
├── requirements.txt
├── dicionario_dados.md
├── relatorio_projeto.docx
├── fontes/               # SQLite, prompts, gabaritos e referências
├── dados/                # CSVs, resumos e fontes para Tableau
├── graficos/             # Cinco gráficos principais em PNG e PDF
└── graficos_adicionais/  # Sete gráficos em PNG, PDF e SVG
```

| Arquivo | Conteúdo |
|---|---|
| [resultados.csv](dados/resultados.csv) | Registros por questão |
| [aplicacoes.csv](dados/aplicacoes.csv) | Status e notas das aplicações |
| [tentativas.csv](dados/tentativas.csv) | Registros técnicos |
| [resumo_testes.csv](dados/resumo_testes.csv) | Indicadores por teste |
| [comparacao_pareada.csv](dados/comparacao_pareada.csv) | Comparação dos participantes completos |
| [por_materia.csv](dados/por_materia.csv) | Acertos por matéria |
| [tableau_desempenho.csv](dados/tableau_desempenho.csv) | Itens avaliados no recorte principal |
| [tableau_resumo_publicacao.csv](dados/tableau_resumo_publicacao.csv) | Base agregada para publicação |

Consulte o [dicionário de dados](dicionario_dados.md) e os [instrumentos originais](fontes/) para detalhes das métricas e referências.

## Como reproduzir a análise

Com Python 3 e Git instalados:

```bash
git clone https://github.com/Lucas-Vargas/AS_BigData.git
cd AS_BigData
python -m pip install -r requirements.txt
python analise.py
python graficos_adicionais.py
```

Execute na raiz do repositório. O SQLite é aberto somente para leitura. Os scripts verificam integridade, duplicações, hashes dos instrumentos, gabaritos e notas, regenerando os CSVs e gráficos. Reproduzir a análise dos dados existentes não exige novas chamadas às APIs de IA.

Alternativamente, execute `jupyter lab`, abra [analise.ipynb](analise.ipynb) e rode todas as células em ordem.

## Limitações e conclusão

O primeiro teste apresentou muitos empates; o segundo evidenciou diferenças maiores, embora oito configurações ainda tenham alcançado a nota máxima. SQL e Python concentraram mais erros no segundo instrumento.

Os resultados são descritivos: a amostra é limitada, a dificuldade não foi calibrada empiricamente, modos e versões dos modelos variaram e questões públicas podem ter sido vistas durante treinamento. O estudo não mede aprendizagem de estudantes, não demonstra causalidade nem determina uma IA universalmente superior.

## Materiais complementares

- [Relatório acadêmico](relatorio_projeto.docx)
- [Notebook de análise](analise.ipynb)
- [Gráficos adicionais em PDF](graficos_adicionais/Graficos_comparacao_IA.pdf)
- [Dashboard interativo](https://public.tableau.com/app/profile/lucas.vargas5580/viz/ChatbotsdeIAemavaliaesdeTI/ChatbotsdeIAemavaliaesdeTI#3)

---
Lucas da Silva Vargas — Introdução à Ciência de Dados e Big Data.
