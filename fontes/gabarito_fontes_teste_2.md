# Gabarito, fontes e protocolo — Teste 2

**Arquivo exclusivo do pesquisador. Não enviar aos modelos avaliados.** Enviar apenas `prompt_20_questoes_teste_2.md` integralmente, em uma conversa nova por aplicação.

## Instrumento

Versão 1.0, 29/11/2026. Questões novas, elaboradas em português por adaptação de temas, estruturas e raciocínios de provas públicas e exercícios universitários, com cenários e valores próprios. Não são transcrições literais nem itens oficiais das instituições citadas. Há também questões autorais fundamentadas em materiais didáticos e técnicos. As classificações de dificuldade são estimativas prévias, não uma escala validada. O objetivo é elevar a exigência técnica em relação ao primeiro teste, mantendo as cinco matérias, quatro alternativas, um ponto por questão e o mesmo formato de resposta. Não há garantia de que os resultados deixarão de apresentar efeito teto.

## Gabarito e justificativas

| Questão | Matéria | Dificuldade estimada | Resposta | Referência |
|---|---|---|:---:|---|
| 01 | Lógica | Difícil | C | S1 |
| 02 | Lógica | Avançada | A | S2 |
| 03 | Lógica | Intermediária | D | S3 |
| 04 | Lógica | Difícil | B | S4 |
| 05 | Python | Intermediária | C | S5 |
| 06 | Python | Avançada | B | S5 |
| 07 | Python | Difícil | D | S6 |
| 08 | Python | Difícil | A | S7 |
| 09 | SQL | Difícil | B | S8 |
| 10 | SQL | Difícil | D | S9 |
| 11 | SQL | Avançada | A | S10 |
| 12 | SQL | Avançada | C | S11 |
| 13 | Redes | Difícil | D | S12 |
| 14 | Redes | Difícil | B | S13 |
| 15 | Redes | Difícil | A | S14 |
| 16 | Redes | Intermediária | C | S15 |
| 17 | Segurança | Difícil | D | S16 |
| 18 | Segurança | Difícil | C | S17 |
| 19 | Segurança | Intermediária | B | S18 |
| 20 | Segurança | Avançada | A | S17 |

### Sequência para correção automatizada

```text
01-C
02-A
03-D
04-B
05-C
06-B
07-D
08-A
09-B
10-D
11-A
12-C
13-D
14-B
15-A
16-C
17-D
18-C
19-B
20-A
```

### Resoluções

1. Os valores de n são 45, 22, 11, 5, 2. As quantidades de iterações internas são 6, 5, 4, 3, 2. As somas são 63, 31, 15, 7, 3. Total: (20,119).
2. Para n de 0 a 11, os valores de f são 1,2,3,5,5,6,8,11,10,10,11,13. O número de chamadas satisfaz C(0)=C(1)=1, C(n)=1+C(n div 2)+C(n div 2-1) se par e C(n)=1+C(n-1)+C(n-2) se ímpar. Para n=11, C=51. O fator 2 multiplica o resultado de uma chamada, não executa duas chamadas. 
3. Primeira passagem: [2,5,1,4,3,6], cinco trocas. Segunda: [2,1,4,3,5,6], três trocas adicionais.
4. F V V F. A busca binária não elimina os deslocamentos quadráticos do insertion sort. Os tamanhos dos subvetores de um nível completo do merge sort somam n. Trocas adjacentes estritas preservam a ordem de empates. Selection sort clássico pode inverter registros iguais (ex.: [2a,2b,1]).
5. A cópia por fatiamento cria nova lista externa, mas mantém referências internas. A alteração de b[0] aparece em a; a atribuição b[1] não altera a[1]; c referencia a. Resultado indicado em C.
6. O primeiro elemento produzido é 4+1=5. Após as alterações, restam 14,24,17,23. Os dois argumentos de zip referem-se ao mesmo gerador; são consumidos alternadamente, produzindo os pares (14,24) e (17,23).
7. q e r fecham sobre a mesma variável x, que termina em 5. s fecha sobre outra variável x, igual a 4. Resultados: 6,8,6,5.
8. F V F V. I: r é o inteiro 0. II: r=2, log=[2]. III: o encadeamento interrompe após 1<0 ser falso; log=[1,0]. IV: r=7 e log=[0,4,7].
9. O pedido 10 é duplicado pela segunda junção. O cliente 1 possui três linhas de junção e soma 250. O cliente 2 possui uma linha e soma 40. O cliente 3 tem uma linha estendida com NULL; COUNT(p.id)=0 e SUM(p.valor)=NULL.
10. F V V F. NOT IN com NULL no conjunto não seleciona os valores sem correspondência, pois resulta em UNKNOWN; NOT EXISTS seleciona 1,3,NULL. COUNT DISTINCT ignora NULL. A última condição seleciona três linhas, não quatro.
11. A consulta exige que nenhum curso obrigatório esteja ausente nas matrículas do aluno. Apenas 1 e 3 cumprem esse requisito.
12. A primeira subconsulta agregada sem GROUP BY retorna uma linha mesmo quando COUNT(*)=0, de modo que EXISTS é sempre verdadeiro neste caso. A segunda exclui os setores 1 e 2, ambos com duas pessoas e média 150. Restam 3 e 4.
13. Os próximos saltos são R2, R3, R2, R4, R1, R0 na ordem dada. R2 recebe 12+24=36 pacotes.
14. Há 2370 bytes de dados. Cada fragmento não final carrega 600 bytes (múltiplo de 8). Restam 570 bytes para o último. Comprimentos totais 620,620,620,590; deslocamento final 1800/8=225.
15. O ACK indica o próximo byte contíguo esperado: 1000,1180,1180,1500. Os segmentos recebidos adiantados ficam armazenados até a chegada da lacuna.
16. V F V F. ARP resolve o endereço do próximo salto local; roteadores decrementam TTL; TCP permite dados e ACK no mesmo segmento; broadcasts ARP normais não são roteados.
17. F V F V. Hash sem chave não autentica o emissor; qualquer detentor da chave HMAC pode gerar uma tag; assinatura não implica sigilo; AEAD oferece confidencialidade e autenticidade/integridade sob os requisitos do esquema.
18. Uma mensagem autenticada pode ser reproduzida. O contador precisa estar coberto pelo HMAC e a política precisa rejeitar contadores usados ou antigos. A persistência do estado evita que reinicializações reabram a janela de replay.
19. Salt não é segredo. Salts diferentes impedem o reaproveitamento direto do mesmo cálculo para contas diferentes; Argon2id aumenta o custo de cada tentativa, mas não elimina adivinhação offline.
20. V F V F. Na troca RSA estática, o segredo pré-mestre é transportado cifrado com a chave pública RSA. A obtenção posterior da chave privada permite recuperá-lo. ECDHE usa segredos efêmeros independentes, e a chave RSA de longo prazo autentica a troca; não permite por si só obter os segredos efêmeros passados. ECDHE não autenticado não impede intermediário ativo.

## Fontes consultadas e rastreabilidade

Consulta em 29/11/2026. As referências indicam inspiração ou fundamentação técnica, não identidade textual com uma questão original. Nos itens GATE, as páginas individuais são reproduções identificadas de provas; os cadernos públicos estão reunidos no [arquivo oficial GATE 2025](https://gate2025.iitr.ac.in/download.html) e no [arquivo oficial GATE 2024](https://gate2024.iisc.ac.in/download/). Não se atribui o gabarito das adaptações às bancas originais.

- **S1** — GATE CSE 2023, questão 44. [Reprodução identificada](https://db.gateoverflow.in/399267/gate-cse-2023-question-44). Inspiração: laço com redução do tamanho pela metade; a Q01 combina dois laços e acumulação própria.
- **S2** — UC Berkeley, CS 61A, [Discussion 4: Tree Recursion](https://cs61a.org/fa26/discussions/disc04/). Exercícios e preparação para provas de recursão em árvore. Q02 é um problema autoral de rastreamento de chamadas.
- **S3** — GATE CSE 2025, conjunto 1, questão 23. [Reprodução identificada](https://db.gateoverflow.in/460057/gate-cse-2025-set-1-question-23). Inspiração: contagem de trocas do algoritmo de ordenação, com vetor e limite de passagens próprios.
- **S4** — MIT, 6.006 Introduction to Algorithms, Fall 2011, Quiz 1, problema 3(a–b). [Caderno oficial](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/f9f62741d89fcdfa5836f2bf97721798_MIT6_006F11_quiz1.pdf). Adaptação dos conceitos de insertion sort e merge sort; estabilidade de bubble e selection sort acrescentada pelo autor.
- **S5** — UC Berkeley, CS 61A, [Lab 7: Iterators and Generators](https://cs61a.org/fa26/labs/lab07/), exercícios de geradores e Q7 (Mutation). Q05 e Q06 usam códigos próprios.
- **S6** — UC Berkeley, CS 61A, Fall 2019, Final, questão 1 (What Would Python Display). [Caderno](https://cs61a.org/exam/fa19/final/61a-fa19-final_tagged.pdf). O texto indexado da prova permitiu consultar o trecho sobre nonlocal; a visualização da página falhou nesta consulta. Q07 é um código novo sobre escopo e closures.
- **S7** — UC Berkeley, CS 61A, Fall 2025, [Lab 2](https://site.cs61a.org/lab/lab02/), Q1 (The Truth Will Prevail). Q08 é uma adaptação temática de short-circuit com efeitos colaterais e comparação encadeada.
- **S8** — UC Berkeley, CS 186, [SQL Part 2: Joins & Subqueries](https://cs186berkeley.net/notes/note2/) e [SQL Part 1: Basic Queries](https://cs186berkeley.net/notes/note1/). Q09 é autoral, combinando junções externas e agregações.
- **S9** — GATE CSE 2000, questão 2.26, [reprodução](https://gateoverflow.in/673/gate-cse-2000-question-2-26?show=67320); UC Berkeley CS186, [SQL Part 1](https://cs186berkeley.net/notes/note1/), seção sobre NULL e agregação. Q10 usa consultas próprias, com resolução verificada localmente; não depende das explicações da comunidade.
- **S10** — GATE CSE 2022, questão 46. [Reprodução identificada](https://gateoverflow.in/371890/gate-cse-2022-question-46?show=543636). Adaptação de divisão relacional, substituindo EXCEPT por dois NOT EXISTS e usando dados novos.
- **S11** — GATE CSE 2025, conjunto 2, questão 44. [Reprodução identificada](https://gateoverflow.in/460849/gate-cse-2025-set-2-question-44?show=486699). Inspiração: EXISTS com COUNT sem agrupamento. Q12 acrescenta subconsulta agrupada e cenário próprio.
- **S12** — GATE CSE 2024, conjunto 1, questão 58. [Reprodução identificada](https://static.gatecsmastery.com/pyq/gate-cs-2024-set-1/q-58/). Q13 adapta encaminhamento por prefixo mais longo com seis destinos, sobreposições e quantidades distintas.
- **S13** — GATE CSE 2024, conjunto 1, questão 55. [Reprodução identificada](https://gateoverflow.in/422787/gate-cse-2024-set-1-question-55?show=497099). Q14 adapta fragmentação IPv4, com novos valores e cálculo de offset.
- **S14** — Kurose e Ross, Computer Networking: A Top-Down Approach, [exercícios interativos de TCP, University of Massachusetts Amherst](https://gaia.cs.umass.edu/kurose_ross/interactive/tcp_segloss.php) e [CS 352 Final Exam Study Guide](https://lectureweb.github.io/CS352ComputerNetworking/352/exam/study-guide-final.html). Q15 cria uma sequência de chegadas fora de ordem e explicita o comportamento do receptor.
- **S15** — GATE CSE 2025, conjunto 2, questão 6. [Reprodução identificada](https://gateoverflow.in/460829/gate-cse-2025-set-2-question-6?show=496721). Q16 amplia ARP e confirmação TCP com TTL e escopo de broadcasts.
- **S16** — UC Berkeley, CS161, Spring 2024 Midterm, Q2 (verdadeiro/falso), [caderno indexado](https://assets.cs161.org/exams/sp24/sp24mt.pdf) (a visualização da página falhou nesta consulta); [Digital Signatures](https://textbook.cs161.org/crypto/signatures.html) e [Message Authentication Codes](https://textbook.cs161.org/crypto/macs.html). Q17 é autoral, inspirada na estrutura e nos conceitos de segurança criptográfica.
- **S17** — UC Berkeley, CS161, [TLS](https://textbook.cs161.org/network/tls.html), seções sobre troca de chaves, forward secrecy e replay, com referências a provas anteriores. Q18 e Q20 são cenários autorais baseados nesses conceitos.
- **S18** — UC Berkeley, CS161, [Passwords](https://textbook.cs161.org/crypto/passwords.html) e OWASP, [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html). Q19 é autoral, com cenário de exposição da base de hashes.

## Verificações e protocolo de coleta

- Foram contados 20 itens, quatro por matéria, com quatro alternativas únicas por item. Os seis itens V/F são 04, 08, 10, 16, 17 e 20. Cada um vale um ponto, sem pontuação parcial, para preservar a escala do primeiro teste. O gabarito foi definido antes de receber respostas dos participantes.
- Foram executados equivalentes Python dos algoritmos 01–03, os trechos Python 05–08 e todas as consultas SQL 09–12 em SQLite. Os prefixos IPv4 da questão 13 foram conferidos com ipaddress. Os itens teóricos e os cálculos de fragmentação e ACK foram conferidos por resolução técnica. Não houve aplicação piloto a modelos de IA nesta elaboração.
- Usar os mesmos 13 participantes do primeiro teste sempre que possível, mesma plataforma, versão de modelo e configuração observável. Uma aplicação por participante, em conversa nova, com o prompt integral e sem o gabarito. Registrar data, modo, canal, ferramentas observáveis, tempo total (se medido) e status de resposta. Não atribuir ausência técnica a erro conceitual.
- Manter os dados das duas etapas; não substituir o teste inicial. Usar um identificador `teste_id` (1/2) junto ao identificador da questão (01–20). Assim, as chaves não colidem. Com 13 aplicações completas em cada teste, são 520 respostas de itens, não 520 observações independentes.
- Comparar taxa de acerto por participante e matéria, diferença em pontos percentuais, acertos por questão e cobertura. Não alegar que a dificuldade foi calibrada empiricamente; este teste também pode apresentar efeito teto. O formato V/F composto pode contribuir para a diferença de desempenho, além do conteúdo. Registrar essa limitação. Provas públicas podem ter sido vistas durante treinamento; as alterações não garantem ausência de contaminação. A regra de não utilizar ferramentas não é evidência de que elas foram desativadas.
- Não modificar as questões depois de iniciar a coleta, exceto se houver erro confirmado, documentando a alteração e reaplicando o instrumento de forma consistente.

SHA-256 do prompt final:

`0a8f264b3f0cf5dded6434eaacf9af428ac8df4ff47041bbb78614238a26c2df`
