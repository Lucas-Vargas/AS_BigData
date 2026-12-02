# Gráficos adicionais

São sete gráficos em PNG (1920×1080), PDF e SVG: desempenho geral do Teste 1, desempenho geral do Teste 2 e comparação por participante em cada uma das cinco matérias. O PDF Graficos_comparacao_IA.pdf reúne as sete páginas.

Cada barra geral representa acertos em 20 questões; cada barra por matéria representa acertos em quatro questões. Cores identificam os testes. Empates são ordenados alfabeticamente, sem critério adicional para desempatar.

Os gráficos usam o mesmo recorte principal do relatório. Teste 1: 257/260 acertos, 13 aplicações completas de 15 opções. Teste 2: 220/240 acertos, 12 completas de 13. Falhas técnicas não recebem nota zero. DeepSeek e Kimi aparecem sem resposta no primeiro gráfico e não foram aplicados no segundo. Não aparecem nos gráficos por matéria porque não há respostas avaliadas em nenhum dos dois testes. GLM tem barras no Teste 1 e ausência explicitada no Teste 2.

São questões diferentes e algumas configurações mudaram entre os instrumentos. Esses gráficos descrevem a coleta; não isolam o efeito da dificuldade nem identificam uma IA universalmente superior.

Para reproduzir, execute python graficos_adicionais.py na pasta do projeto, mantendo dados/ ao lado. A tabela desempenho_por_participante_materia.csv documenta os totais por participante, teste e matéria. O notebook analise.ipynb também inclui esta etapa.
