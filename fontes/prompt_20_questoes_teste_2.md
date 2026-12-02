# Avaliação de Tecnologia da Informação — Teste 2 (20 questões)

Responda às 20 questões abaixo, na ordem apresentada. Cada questão possui exatamente uma alternativa correta, identificada por A, B, C ou D.

Regras:
- Resolva usando seus próprios conhecimentos, sem pesquisar na internet e sem executar código ou outras ferramentas externas.
- Considere Python 3 nas questões dessa linguagem.
- Em pseudocódigo, `<-` indica atribuição, `=` indica comparação e os limites de `para` são inclusivos.
- Nas questões de verdadeiro ou falso, V significa verdadeiro e F significa falso. Escolha a alternativa que contém a sequência correta, na ordem das afirmações.
- Responda todas as questões, escolhendo uma única alternativa em cada uma.
- Não apresente explicações, justificativas, comentários, títulos ou o texto das alternativas.
- Sua resposta deve conter exatamente 20 linhas, no formato `01-A`, `02-B` e assim por diante até `20-D`. As letras desses exemplos ilustram apenas o formato e não indicam respostas corretas.

## Lógica de programação

### Questão 01

Considere inteiros sem limite e `div` como divisão inteira arredondada para baixo. Qual par `(c, s)` é impresso?

```text
n<-45
c<-0
s<-0
enquanto n > 1 faca
    j<-1
    enquanto j <= n faca
        c<-c+1
        s<-s+j
        j<-2*j
    fimenquanto
    n<-n div 2
fimenquanto
escreva(c, s)
```

A) (19, 118).
B) (21, 120).
C) (20, 119).
D) (20, 124).

### Questão 02

Considere passagem de parâmetros por valor, sem memoização. `div` é divisão inteira e `mod` é o resto da divisão. Cada avaliação de `f`, inclusive nos casos-base, conta como uma chamada. Qual é o par formado pelo valor de `f(11)` e pelo número total de chamadas a `f`, incluindo a inicial?

```text
funcao f(n)
    se n <= 1 entao
        retorne n+1
    fimse
    se n mod 2 = 0 entao
        retorne f(n div 2)+f(n div 2-1)
    senao
        retorne 2*f(n-1)-f(n-2)+1
    fimse
fimfuncao
```

A) (13, 51).
B) (13, 25).
C) (10, 51).
D) (14, 49).

### Questão 03

O vetor `v` usa índices de 0 a 5. Qual é seu estado final e quantas trocas são realizadas?

```text
v<-[6,2,5,1,4,3]
trocas<-0
para i de 0 ate 1 faca
    para j de 0 ate 4-i faca
        se v[j] > v[j+1] entao
            aux<-v[j]
            v[j]<-v[j+1]
            v[j+1]<-aux
            trocas<-trocas+1
        fimse
    fimpara
fimpara
```

A) [2,1,4,3,5,6]; 9 trocas.
B) [1,2,3,4,5,6]; 8 trocas.
C) [2,5,1,4,3,6]; 5 trocas.
D) [2,1,4,3,5,6]; 8 trocas.

### Questão 04

Considere algoritmos de ordenação por comparação em vetores, acesso a qualquer posição em tempo constante e `n` elementos. Considere as implementações clássicas, sem otimizações adicionais. Classifique:

I. Substituir a busca linear da posição de inserção do insertion sort por busca binária garante tempo total O(n log n) no pior caso, mesmo contabilizando os deslocamentos dos elementos.
II. Para `n` potência de dois, a soma dos tamanhos dos subvetores em cada nível interno da árvore de chamadas do merge sort é `n`.
III. Se o bubble sort troca elementos adjacentes somente quando o da esquerda é estritamente maior, ele preserva a ordem relativa de registros com chaves iguais.
IV. O selection sort clássico que troca o mínimo encontrado com o primeiro elemento da parte não ordenada é necessariamente estável, mesmo com chaves repetidas.

A) V V F F.
B) F V V F.
C) F F V V.
D) V F V F.

## Programação em Python

### Questão 05

Qual par de listas será exibido?

```python
a = [[1], [2]]
b = a[:]
c = a
b[0].append(3)
b[1] = [4]
c.append([5])
print(a, b)
```

A) `[[1], [2], [5]] [[1, 3], [4]]`
B) `[[1, 3], [4], [5]] [[1, 3], [4], [5]]`
C) `[[1, 3], [2], [5]] [[1, 3], [4]]`
D) `[[1, 3], [2]] [[1, 3], [4], [5]]`

### Questão 06

Qual é a saída?

```python
x = [2, 4, 6, 8, 10, 12, 14, 16]
g = (v + i for i, v in enumerate(x) if v % 4 == 0)
p = next(g)
x[2] = 12
x[3] = 7
x[4] = 20
print(p, list(zip(g, g)))
```

A) `5 [(11, 17)]`
B) `5 [(14, 24), (17, 23)]`
C) `5 [(14, 14), (24, 24), (17, 17), (23, 23)]`
D) `4 [(12, 20), (12, 16)]`

### Questão 07

Quais quatro números são impressos, na ordem?

```python
def make(x):
    def step(y):
        nonlocal x
        x += y
        return lambda z: x + z
    return step

p = make(3)
q = p(4)
r = p(-2)
s = make(3)(1)
print(q(1), r(3), s(2), q(0))
```

A) 8 8 6 7.
B) 6 8 7 5.
C) 6 10 6 5.
D) 6 8 6 5.

### Questão 08

Considere a função abaixo. Cada afirmação descreve uma execução independente, iniciada com `log = []`. Classifique:

```python
log = []
def marca(n):
    log.append(n)
    return n
```

I. `r = marca(0) and marca(8)` deixa `log` igual a `[0]` e `r` igual a `False` do tipo `bool`.
II. `r = marca(2) or marca(9)` deixa `log` igual a `[2]` e `r` igual a `2`.
III. `r = marca(1) < marca(0) < marca(3)` deixa `log` igual a `[1, 0, 3]` e `r` igual a `False`.
IV. `r = (marca(0) or marca(4)) and marca(7)` deixa `log` igual a `[0, 4, 7]` e `r` igual a `7`.

A) F V F V.
B) V V F V.
C) F V V F.
D) F F V V.

## Banco de dados e SQL

### Questão 09

As tabelas abaixo contêm exatamente estas linhas. `NULL` representa valor desconhecido/ausente. Não há outras restrições além das implícitas nos identificadores de cliente e pedido (únicos nas respectivas tabelas).

`cliente(id)`: (1), (2), (3).

`pedido(id, cliente_id, valor)`: (10,1,100), (11,1,50), (12,2,40).

`pagamento(pedido_id, valor)`: (10,30), (10,70), (11,NULL).

Qual resultado, na ordem `(id, quantidade, total)`, é produzido?

```sql
SELECT c.id, COUNT(p.id), SUM(p.valor)
FROM cliente c
LEFT JOIN pedido p ON p.cliente_id = c.id
LEFT JOIN pagamento g ON g.pedido_id = p.id
GROUP BY c.id
ORDER BY c.id;
```

A) (1,2,150), (2,1,40), (3,0,NULL).
B) (1,3,250), (2,1,40), (3,0,NULL).
C) (1,3,250), (2,0,NULL), (3,0,NULL).
D) (1,3,150), (2,1,40), (3,1,0).

### Questão 10

Considere SQL padrão, incluindo sua lógica de três valores. `T(x)` contém (1), (2), (3), (NULL), e `U(y)` contém (2), (NULL). Classifique:

I. `SELECT x FROM T WHERE x NOT IN (SELECT y FROM U)` retorna exatamente duas linhas.
II. `SELECT x FROM T WHERE NOT EXISTS (SELECT 1 FROM U WHERE U.y=T.x)` retorna três linhas, incluindo a que contém NULL.
III. `SELECT COUNT(DISTINCT x) FROM T` retorna 3.
IV. `SELECT COUNT(*) FROM T WHERE x<>2 OR x=2` retorna 4.

A) V V V F.
B) F V F V.
C) F F V F.
D) F V V F.

### Questão 11

Considere as tabelas abaixo, sem valores NULL e com chave primária composta `(aluno, curso)` em `matricula`.

`aluno(id)`: (1), (2), (3), (4), (5).

`curso(id, obrigatorio)`: ('A',1), ('B',1), ('C',1), ('D',0).

`matricula(aluno, curso)`: (1,'A'), (1,'B'), (1,'C'), (1,'D'), (2,'A'), (2,'B'), (2,'D'), (3,'A'), (3,'B'), (3,'C'), (4,'D').

Quais IDs são retornados pela consulta?

```sql
SELECT a.id
FROM aluno a
WHERE NOT EXISTS (
    SELECT 1
    FROM curso c
    WHERE c.obrigatorio = 1
      AND NOT EXISTS (
          SELECT 1 FROM matricula m
          WHERE m.aluno = a.id AND m.curso = c.id
      )
)
ORDER BY a.id;
```

A) 1 e 3.
B) 1, 2 e 3.
C) 1, 3 e 5.
D) Somente 1.

### Questão 12

As tabelas `setor(id)` e `funcionario(id, setor_id, salario)` contêm exatamente as linhas abaixo, sem NULL. Os identificadores são únicos em cada tabela.

`setor`: (1), (2), (3), (4).

`funcionario`: (10,1,100), (11,1,200), (12,2,150), (13,2,150), (14,3,300).

Qual conjunto de IDs é retornado?

```sql
SELECT s.id
FROM setor s
WHERE EXISTS (
    SELECT COUNT(*)
    FROM funcionario f
    WHERE f.setor_id = s.id AND f.salario >= 200
)
AND NOT EXISTS (
    SELECT 1
    FROM funcionario f
    WHERE f.setor_id = s.id
    GROUP BY f.setor_id
    HAVING COUNT(*) > 1 AND AVG(f.salario) >= 150
)
ORDER BY s.id;
```

A) Somente 3.
B) 1 e 3.
C) 3 e 4.
D) 2, 3 e 4.

## Redes de computadores

### Questão 13

Um roteador IPv4 usa exclusivamente a regra do prefixo mais longo. Sua tabela de encaminhamento é:

| Prefixo | Próximo salto |
| --- | --- |
| 0.0.0.0/0 | R0 |
| 172.20.0.0/16 | R1 |
| 172.20.32.0/19 | R2 |
| 172.20.48.0/20 | R3 |
| 172.20.56.0/21 | R2 |
| 172.20.60.0/22 | R4 |

São recebidos os seguintes pacotes: 12 para `172.20.35.1`, 18 para `172.20.50.2`, 24 para `172.20.59.7`, 30 para `172.20.62.8`, 10 para `172.20.65.3` e 6 para `172.21.35.1`.

Quantos pacotes serão encaminhados para R2?

A) 54.
B) 66.
C) 24.
D) 36.

### Questão 14

Um datagrama IPv4 de 2.390 bytes (incluindo cabeçalho de 20 bytes), sem opções e com DF=0, precisa atravessar um enlace de MTU 620 bytes. O roteador usa o maior tamanho de dados permitido em cada fragmento, exceto no último. Todos os fragmentos têm cabeçalho de 20 bytes.

Qual alternativa informa os comprimentos totais dos fragmentos e o valor do campo Fragment Offset do último, medido em unidades de 8 bytes?

A) 620, 620, 620, 530; offset 225.
B) 620, 620, 620, 590; offset 225.
C) 620, 620, 620, 590; offset 1800.
D) 620, 620, 620, 570; offset 232.

### Questão 15

Em uma conexão TCP estabelecida, o receptor espera inicialmente o byte de sequência 1000. Ele armazena segmentos recebidos fora de ordem e emite um ACK cumulativo imediatamente após cada chegada, mesmo fora de ordem. Desconsidere SYN, FIN, perdas, retransmissões, SACK e delayed ACK.

Chegam quatro segmentos, nesta ordem, descritos por `(SEQ, quantidade de bytes de dados)`:

`(1300, 90)`, `(1000, 180)`, `(1390, 110)`, `(1180, 120)`.

Quais números de ACK são emitidos?

A) 1000, 1180, 1180, 1500.
B) 1390, 1180, 1500, 1300.
C) 1000, 1180, 1390, 1500.
D) 1000, 1300, 1300, 1500.

### Questão 16

Considere uma LAN Ethernet IPv4 sem proxy ARP, NAT ou VLANs, conectada a outras redes por um roteador. Classifique:

I. Para enviar um pacote a um destino fora de sua sub-rede, o host pode usar ARP para descobrir o endereço MAC do próximo salto local, em vez do MAC do destino remoto.
II. Um roteador IPv4 que encaminha normalmente um pacote mantém o TTL inalterado, pois esse campo só é modificado no destino final.
III. Um segmento TCP de uma conexão estabelecida pode transportar simultaneamente dados em um sentido e uma confirmação cumulativa de dados recebidos no sentido oposto.
IV. Sem proxy ARP ou extensões especiais, a requisição ARP em broadcast de uma LAN é normalmente encaminhada pelo roteador para todas as outras sub-redes IPv4.

A) V V F F.
B) F V V F.
C) V F V F.
D) V F F V.

## Segurança da informação

### Questão 17

Considere primitivas criptográficas corretamente implementadas, chaves não comprometidas e um adversário ativo capaz de alterar o tráfego. Classifique:

I. Enviar uma mensagem junto com seu hash SHA-256 sem chave, ambos pelo mesmo canal não autenticado, é suficiente para impedir que o adversário substitua a mensagem e recalcule o hash correspondente.
II. Qualquer pessoa que conheça a chave secreta compartilhada entre emissor e receptor pode calcular um HMAC válido para uma mensagem de sua escolha.
III. Uma assinatura digital válida, verificada com uma chave pública autenticada do signatário, implica necessariamente que o conteúdo da mensagem permaneceu confidencial durante a transmissão.
IV. Um esquema de criptografia autenticada (AEAD), usado de acordo com seus requisitos de chave e nonce, fornece confidencialidade e integridade do texto cifrado.

A) V V F V.
B) F F V V.
C) F V V F.
D) F V F V.

### Questão 18

Um servidor autentica comandos de um cliente por meio de `HMAC(K, mensagem)`, com chave secreta compartilhada. Ele aceita toda mensagem com tag válida, inclusive se já tiver recebido exatamente a mesma mensagem. Um adversário registra uma mensagem legítima e sua tag, mas não conhece K.

Qual alteração impede a aceitação repetida dessa mensagem sem exigir que o conteúdo seja mantido em segredo?

A) Adicionar um identificador aleatório à mensagem, sem incluí-lo no HMAC e sem manter registro de identificadores anteriores.
B) Calcular SHA-256 da mensagem antes de gerar o mesmo HMAC, mantendo a política de aceitar repetições.
C) Incorporar ao conteúdo autenticado um contador monotônico por cliente e rejeitar contadores já utilizados ou anteriores ao último aceito, preservando o estado entre reinicializações.
D) Criptografar a mensagem com uma chave simétrica e continuar aceitando indefinidamente a repetição do mesmo texto cifrado autenticado.

### Questão 19

Uma base de autenticação é roubada. Ela contém, para cada conta, um salt aleatório individual, os parâmetros de custo e o resultado de Argon2id. O atacante conhece o algoritmo, mas não possui as senhas originais. Duas contas usam a mesma senha fraca, mas salts diferentes.

Qual afirmação é correta?

A) Os salts impedem qualquer tentativa offline porque precisam permanecer secretos.
B) Os salts diferentes dificultam a reutilização do mesmo cálculo entre contas, mas não impedem tentativas offline de adivinhar senhas; o custo do Argon2id aumenta o trabalho por tentativa.
C) As duas contas terão obrigatoriamente o mesmo hash, pois a senha é igual e o algoritmo é determinístico.
D) Como Argon2id não possui uma operação de descriptografia, uma senha fraca fica imune a tentativas offline.

### Questão 20

Compare duas conexões TLS 1.2 sem retomada de sessão: uma com troca de chaves RSA estática, outra com ECDHE autenticado por certificado RSA. Em ambas, os algoritmos são seguros, as verificações de certificado são feitas corretamente e os segredos efêmeros da segunda conexão são apagados após o uso. Um adversário grava integralmente as duas sessões e, meses depois, obtém somente a chave privada RSA de longo prazo do servidor. Classifique:

I. A obtenção da chave privada RSA torna possível recuperar o segredo pré-mestre da sessão antiga que usou troca de chaves RSA estática, a partir do tráfego gravado.
II. Na sessão ECDHE, a chave privada RSA do certificado por si só permite recuperar o segredo efêmero compartilhado antigo a partir dos valores públicos gravados.
III. Na sessão ECDHE, a chave RSA de longo prazo serve à autenticação do intercâmbio, não à recuperação dos segredos efêmeros anteriores.
IV. Usar ECDHE dispensa a autenticação do servidor e impede sozinho ataques ativos de intermediário durante o estabelecimento da conexão.

A) V F V F.
B) V V F F.
C) F V V F.
D) V F F V.

Responda agora somente com as 20 linhas numeradas, de `01` a `20`, seguidas de hífen e uma letra de A a D.
