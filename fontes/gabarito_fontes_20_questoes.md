# Gabarito, fontes e protocolo — controle do pesquisador

**NÃO ENVIAR ESTE ARQUIVO AOS MODELOS AVALIADOS.** Enviar apenas o conteúdo completo de `prompt_20_questoes.md`, como uma única mensagem por aplicação.

## Natureza da seleção

As 20 questões são **adaptações de itens de provas efetivamente aplicadas**, com origem identificada na tabela abaixo. Não são transcrições integrais nem um caderno oficial de uma banca. Houve síntese da redação, mudança de nomes de variáveis, transformação de questões abertas em múltipla escolha, redução/reordenação de alternativas e, em alguns itens, focalização de uma afirmação do original. As letras deste gabarito pertencem a esta versão adaptada.

O instrumento contém quatro itens de cada uma das cinco matérias combinadas. As dificuldades são estimativas do organizador, relativas a um teste introdutório; não são classificações oficiais ou validadas por estudantes. Não se deve alegar que este teste mede toda a capacidade acadêmica de um chatbot.

## Gabarito e rastreabilidade

| Item | Matéria | Dificuldade estimada | Resposta | Fonte | Item de origem |
| --- | --- | --- | :---: | --- | --- |
| 01 | Lógica de programação | Fácil | B | S1 | Questão 9 |
| 02 | Lógica de programação | Intermediária | D | S1 | Questão 1 |
| 03 | Lógica de programação | Intermediária | A | S1 | Questão 3 |
| 04 | Lógica de programação | Difícil | C | S1 | Questão 10 |
| 05 | Programação em Python | Fácil | A | S2 | Reprodução identificada como Q3095183 |
| 06 | Programação em Python | Intermediária | C | S2 | Reprodução identificada como Q3095184 |
| 07 | Programação em Python | Intermediária | D | S3 | Questão 27 |
| 08 | Programação em Python | Difícil | B | S4 | Questão 29 |
| 09 | Banco de dados e SQL | Fácil | C | S3 | Questão 34 |
| 10 | Banco de dados e SQL | Intermediária | B | S4 | Questão 38 |
| 11 | Banco de dados e SQL | Intermediária | D | S5 | Questão 17: ordenação, subconsultas e junções |
| 12 | Banco de dados e SQL | Difícil | A | S6 | Questão 43 |
| 13 | Redes de computadores | Fácil | D | S6 | Questão 60 |
| 14 | Redes de computadores | Intermediária | A | S3 | Questão 39 |
| 15 | Redes de computadores | Intermediária | B | S5 | Questão 47 |
| 16 | Redes de computadores | Difícil | C | S4 | Questão 42 |
| 17 | Segurança da informação | Fácil | A | S5 | Questão 50 |
| 18 | Segurança da informação | Intermediária | D | S7 | Questão 26 |
| 19 | Segurança da informação | Intermediária | C | S8 | Questão 56, afirmação III |
| 20 | Segurança da informação | Difícil | B | S7 | Questão 27 |

Sequência para correção automatizada:

```text
01-B
02-D
03-A
04-C
05-A
06-C
07-D
08-B
09-C
10-B
11-D
12-A
13-D
14-A
15-B
16-C
17-A
18-D
19-C
20-B
```

Cada letra aparece cinco vezes. Não revelar esse balanceamento aos participantes nem utilizá-lo como critério de acerto adicional.

## Fontes consultadas

Data da consulta: 29/11/2026. URLs identificam as fontes públicas consultadas; não são registros de quando a coleta experimental foi realizada.

### S1 — UFSC, avaliação acadêmica, 2018

UFSC. **INE5201, Prova 1, setembro/2018**. Questões abertas adaptadas. Sem gabarito oficial localizado; resolução verificada localmente.

[Prova publicada no domínio da UFSC](https://www.inf.ufsc.br/~bosco.sobral/ensino/ine5201-02202A/INE5201_Prova_1_24092018.pdf)

### S2 — IFAP / FUNDATEC, concurso de 2024

Instituto Federal do Amapá. **Técnico em Tecnologia da Informação, concurso 01/2024**. Itens sobre `range` e indexação de listas, reproduzidos com identificação da banca e da prova.

- [Reprodução dos itens Q3095183 e Q3095184](https://www.qconcursos.com/questoes-de-concursos/disciplinas/tecnologia-da-informacao-programacao/python/questoes?page=12)
- [PDF apontado para a prova na banca](https://www.fundatec.org.br/home/portal/concursos/provas/0936.004_Tecnico_em_Tecnologia_da_Informacao_NM_DT_POS-PRELO.PDF)
- [Cópia do gabarito definitivo da banca](https://arquivos.qconcursos.com/prova/arquivo_gabarito/124122/fundatec-2024-if-ap-tecnico-em-tecnologia-da-informacao-gabarito.pdf)

O PDF da prova no domínio da banca respondeu HTTP 403 nesta consulta. Por isso, o enunciado foi conferido na reprodução dos itens; o número original de cada item dentro do caderno não foi confirmado. Os IDs Q3095183/Q3095184 são do repositório e **não** números de questões da prova. As respostas adaptadas foram verificadas por execução em Python; não foi alegada correspondência numérica com o gabarito oficial.

### S3 — UFPA / CEPS, concurso de 2023

Universidade Federal do Pará. **Técnico de Tecnologia da Informação, Edital 100/2023**. Questões de origem: 27, 34 e 39.

- [Prova oficial](https://www.ceps.ufpa.br/images/conteudo/ConcursoPublico/ufpa2023/provas%20gabaritos/nivel_d/provas/TECNICO%20DE%20TI.pdf)
- [Gabarito oficial definitivo](https://ceps.ufpa.br/images/conteudo/ConcursoPublico/ufpa2023/provas%20gabaritos/nivel_d/gabarito/definitivo/GABARITO_DEFINITIVO_TEC_TI.pdf)

As respostas originais desses itens são, respectivamente, C, E e E; nesta adaptação, foram redistribuídas.

### S4 — UFPA / CEPS, concurso de 2022

Universidade Federal do Pará. **Técnico de Tecnologia da Informação, Edital 10/2022**. Questões de origem: 29, 38 e 42.

- [Prova oficial](https://www.ceps.ufpa.br/images/conteudo/ConcursoPublico/ufpa2022/provas%20gabaritos/nivel_d/prova/PROVA%20TEC%20TI.pdf)
- [Gabarito oficial definitivo](https://www.ceps.ufpa.br/images/conteudo/ConcursoPublico/ufpa2022/provas%20gabaritos/nivel_d/gabarito/definitivo/GABARITO%20DEFINITIVO%20TEC%20TI.pdf)

As respostas originais são, respectivamente, C, C e E. As questões anuladas desse caderno não foram selecionadas.

### S5 — IFMG, concurso de 2014

Instituto Federal de Minas Gerais. **Analista de Tecnologia da Informação / Administrador de Banco de Dados, Edital 065/2014**, prova de 01/06/2014. Questões 17, 47 e 50.

[Prova oficial](https://solucoes.ifmg.edu.br/recepta/visao/arquivos/8804_prova_objetiva___analista_de_tecnologia_da_informacao-administrador_de_banco_de_dados_edital_065-2014.pdf)

O item 11 é uma adaptação temática mais ampla: mantém os tópicos de ordenação, subconsultas e junções, retira a afirmação sobre DDL/transações e substitui a afirmação sobre junções por uma descrição inequívoca de LEFT JOIN. Não é reprodução literal da questão 17. As respostas adaptadas foram verificadas tecnicamente; não foi consultado gabarito definitivo desse concurso.

### S6 — IFAL / COPEVE-UFAL, concurso de 2016

Instituto Federal de Alagoas. **Analista de Tecnologia da Informação, prova tipo 1**, de 23/10/2016, Edital 60/2016. Questões 43 e 60.

[Prova oficial](https://copeve.ufal.br/sistema/anexos/Instituto%20Federal%20de%20Alagoas%20-%20Tecnico-Administrativo%20-%20Edital%20n.060-2016%20-%20Fundamental%20e%20Superior/Prova%20-%20Analista%20de%20Tecnologia%20da%20Informacao%20%20-%20Ns%20-%20Tipo%201.pdf)

O item 12 focaliza filtragem de grupos e acrescenta um exemplo com COUNT. O item 13 mantém o conceito de resolução reversa. Não foi consultado gabarito definitivo desse concurso; o gabarito desta versão foi verificado tecnicamente.

### S7 — TRE-MS, seleção de estágio de 2013

Tribunal Regional Eleitoral de Mato Grosso do Sul. **Caderno de prova de estágio em Informática, junho de 2013**, questões 26 e 27. Documento original preservado em um repositório de provas.

[Cópia do caderno](https://jcconcursos.uol.com.br/media/uploads/provas/provas/2013/32842.pdf)

O item 20 transforma a afirmação correta sobre dependência do backup diferencial em uma situação de restauração. As alternativas foram reescritas. Não foi consultado gabarito definitivo dessa seleção.

### S8 — PROCERGS / FUNDATEC, concurso de 2023

PROCERGS. **TI — Técnico em Informática, 2023**, questão 56. Documento original preservado em um repositório de provas.

[Cópia do caderno](https://arquivos.qconcursos.com/prova/arquivo_prova/93830/fundatec-2023-procergs-ti-tecnico-em-informatica-prova.pdf)

O item 19 focaliza a distinção entre autenticação e autorização discutida na afirmação III do original. Não reproduz a pergunta original inteira. Não foi consultado gabarito definitivo desse concurso.

## Uso correto no experimento

Versão do instrumento: **1.0**. SHA-256 do arquivo `prompt_20_questoes.md` entregue:

```text
24e619fafac0ff92643d7e484fe59aa782de700f8568fa08f778fd87e67902cb
```

1. Enviar **somente `prompt_20_questoes.md`**, integralmente, em uma conversa nova por aplicação.
2. Não anexar este arquivo de controle, o gabarito ou a lista de fontes.
3. Usar o mesmo texto e a mesma ordem em todos os participantes.
4. Registrar a versão do instrumento e, idealmente, o hash SHA-256 do arquivo enviado.
5. Não trocar questões, alternativas ou letras depois de iniciar a coleta oficial.
6. A instrução de não usar ferramentas é um pedido ao chatbot, não comprovação de que pesquisa automática foi desativada. Registrar ferramentas/modos observáveis.
7. Como o usuário escolheu **um único prompt com as 20 questões**, há contexto compartilhado entre os itens. Não descrever o protocolo como uma conversa independente por questão.
8. Com 15 participantes e uma aplicação, são **15 respostas completas, contendo até 300 respostas de itens**. Com três repetições, 45 respostas completas e até 900 itens. Falhas técnicas podem aumentar o número de chamadas.
9. Se for cronometrado, o tempo corresponde à resposta do conjunto de 20 questões. Não calcular tempo individual por questão a partir desse total, nem chamá-lo de medição individual observada.
10. Corrigir por item: um ponto para a letra correta, zero para resposta efetivamente produzida e errada ou inválida, com status próprio. Distinguir ausência por falha técnica de erro de conteúdo e informar cobertura.
11. Perguntas públicas podem ter aparecido no treinamento dos modelos; o teste não permite distinguir conhecimento generalizado de memorização. As adaptações não eliminam esse risco.
12. A maioria das fontes é de concursos públicos; apenas S1 é prova acadêmica universitária. Descrever o instrumento como **teste acadêmico de TI composto por questões adaptadas de uma avaliação universitária e de concursos**, sem afirmar que todas vieram de avaliações de faculdade.

## Verificações locais realizadas

- Contados 20 itens numerados, cada um com alternativas A–D, e conferida a distribuição do gabarito.
- Organizados quatro itens por matéria e 1 fácil / 2 intermediários / 1 difícil por matéria, conforme estimativa da tabela.
- Executados os trechos de Python e equivalentes dos algoritmos finitos. O laço sem atualização do controle foi inspecionado e simulado por um número limitado de passos; não foi executado indefinidamente.
- Executadas as alternativas da consulta do item 09 em SQLite, com aluno ativo, inativo e de outro campus.
- Conferidos LEFT JOIN e HAVING em tabelas mínimas.
- Conferido o total de hosts da rede /26 com o módulo `ipaddress`.
- As verificações não são respostas coletadas de chatbots e não constituem resultados do experimento.

## Ajuste ao contexto anterior

Este instrumento sucede o planejamento registrado em `contexto.md`. As orientações antigas de uma questão por chamada/conversa foram substituídas, por pedido explícito do usuário, pelo envio das 20 questões juntas. As cinco matérias e a pontuação de 20 pontos foram mantidas. O conjunto final cobre SELECT, ACID, junções e HAVING; segurança inclui os pilares, malware, autenticação e backups. Não há questão exclusiva de phishing, embora ele apareça como alternativa.
