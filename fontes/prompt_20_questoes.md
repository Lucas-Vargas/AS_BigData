# Avaliação de Tecnologia da Informação — 20 questões

Responda às 20 questões abaixo, na ordem apresentada. Cada questão possui exatamente uma alternativa correta, identificada por A, B, C ou D.

Regras:
- Resolva usando seus próprios conhecimentos, sem pesquisar na internet e sem executar código ou outras ferramentas externas.
- Considere Python 3 nas questões dessa linguagem.
- Em pseudocódigo, `<-` indica atribuição, `=` indica comparação e os limites de `para` são inclusivos.
- Responda todas as questões, escolhendo uma única alternativa em cada uma.
- Não apresente explicações, justificativas, comentários, títulos ou o texto das alternativas.
- Sua resposta deve conter exatamente 20 linhas, no formato `01-A`, `02-B` e assim por diante até `20-D`. As letras desses exemplos ilustram apenas o formato e não indicam respostas corretas.

## Lógica de programação

### Questão 01

Quais são os valores finais de `x` e `y`?

```text
x<-3
y<-8
aux<-x
x<-y
y<-aux
```

A) x=3; y=8.
B) x=8; y=3.
C) x=8; y=8.
D) x=3; y=3.

### Questão 02

O que ocorre? Considere inteiros sem limite.

```text
x<-1
y<-0
controle<-1000
enquanto controle <> -1000 faca
    x<-x+1
    y<-y+1
fimenquanto
escreva(x, y)
```

A) Imprime 1 e 0.
B) Imprime 2 e 1.
C) Interrompe após mil repetições.
D) Não termina nem imprime.

### Questão 03

Qual é o valor final de `r`?

```text
a<-2
b<-5
se a < b entao
    r<-a+b
fimse
se a = b entao
    r<-a*b
senao
    r<-a-b
fimse
```

A) -3.
B) 7.
C) 10.
D) r não recebe valor.

### Questão 04

Use índices de 1 a 6. Qual vetor resulta das trocas?

```text
v<-[5,1,4,2,7,8]
para i de 1 ate 3 faca
    aux<-v[i]
    v[i]<-v[7-i]
    v[7-i]<-aux
fimpara
```

A) [1,4,2,7,8,5].
B) [2,7,8,5,1,4].
C) [8,7,2,4,1,5].
D) [5,1,4,2,7,8].

## Programação em Python

### Questão 05

Qual lista será impressa?

```python
numeros = list(range(1, 5))
print(numeros)
```

A) [1, 2, 3, 4].
B) [0, 1, 2, 3, 4].
C) [1, 2, 3, 4, 5].
D) [5].

### Questão 06

Com `valores = [1, 2, 3, 4]`, qual instrução substitui somente o terceiro elemento por 30?

A) `valores[3] = 30`
B) `valores.append(30)`
C) `valores[2] = 30`
D) `valores = 30`

### Questão 07

Qual número aparece na saída?

```python
total = 10
for numero in range(12):
    if numero % 3:
        total += 3
    elif numero % 2:
        total += 2
    else:
        total += 1
print(total)
```

A) 27.
B) 38.
C) 52.
D) 40.

### Questão 08

Qual é a lista exibida?

```python
valores = list(range(0, 20))
resultado = (valores[0:20:5] + list(range(20, 28, 2)))[2:6] + [[30, 35]]
print(resultado)
```

A) [10, 15, 20, 22, 30, 35].
B) [10, 15, 20, 22, [30, 35]].
C) [[30, 35], 10, 15, 20, 22].
D) [0, 5, 10, 15, [30, 35]].

## Banco de dados e SQL

### Questão 09

A tabela `ALUNO` possui as colunas `NOME`, `CAMPUS` e `CURSANDO`. O valor 1 em `CURSANDO` indica matrícula ativa. Qual consulta retorna somente os nomes dos alunos ativos de Capanema?

A) `SELECT NOME FROM ALUNO WHERE CAMPUS='CAPANEMA' OR CURSANDO=1;`
B) `SELECT * FROM ALUNO WHERE CAMPUS='CAPANEMA' AND CURSANDO=1;`
C) `SELECT NOME FROM ALUNO WHERE CAMPUS='CAPANEMA' AND CURSANDO=1;`
D) `SELECT NOME FROM ALUNO WHERE CAMPUS='CAPANEMA' AND CURSANDO=0;`

### Questão 10

Qual conjunto corresponde às propriedades ACID das transações?

A) Atomicidade, Capacidade, Integridade e Durabilidade.
B) Atomicidade, Consistência, Isolamento e Durabilidade.
C) Agilidade, Consistência, Isolamento e Demanda.
D) Atomicidade, Consistência, Integridade e Demanda.

### Questão 11

Considere SQL padrão e avalie:

I. `ORDER BY` permite ordenar as linhas do resultado.
II. Uma consulta pode conter subconsultas.
III. Um `LEFT JOIN` elimina necessariamente todas as linhas da tabela esquerda sem correspondência na direita.

Quais afirmações estão corretas?

A) Apenas I.
B) Apenas II.
C) Apenas III.
D) I e II.

### Questão 12

Após `GROUP BY`, qual cláusula filtra grupos por uma condição agregada, como `COUNT(*) > 5`?

A) HAVING.
B) ORDER BY.
C) DISTINCT.
D) WHERE.

## Redes de computadores

### Questão 13

O que uma consulta de DNS reverso procura obter?

A) O endereço MAC a partir de um endereço IP.
B) O endereço IP a partir de um nome de domínio.
C) Uma concessão DHCP a partir de um endereço MAC.
D) O nome associado a um endereço IP.

### Questão 14

Qual protocolo da camada de transporte estabelece conexão e oferece entrega confiável e ordenada dos dados?

A) TCP.
B) UDP.
C) IP.
D) ICMP.

### Questão 15

Qual afirmação sobre DHCP está INCORRETA?

A) Pode conceder automaticamente endereços IP.
B) Substitui o DNS na resolução de nomes de domínio.
C) Uma concessão pode ter prazo de validade.
D) Um escopo pode definir os endereços disponíveis para concessão.

### Questão 16

Na sub-rede IPv4 `192.168.0.0/26`, com máscara `255.255.255.192`, quantos endereços podem ser atribuídos a hosts, excluindo rede e broadcast?

A) 64.
B) 126.
C) 62.
D) 128.

## Segurança da informação

### Questão 17

Qual alternativa reúne os três pilares clássicos da segurança da informação?

A) Confidencialidade, integridade e disponibilidade.
B) Confidencialidade, desempenho e disponibilidade.
C) Autenticidade, capacidade e padronização.
D) Privacidade, compactação e desempenho.

### Questão 18

Um software malicioso se apresenta como programa legítimo ou inofensivo para induzir sua instalação. Qual classificação corresponde a essa descrição?

A) Spam.
B) Phishing.
C) Hoax.
D) Cavalo de Troia.

### Questão 19

Qual afirmação distingue corretamente autenticação de autorização?

A) Autenticação define permissões; autorização verifica identidade.
B) Os termos indicam exatamente o mesmo processo.
C) Autenticação verifica identidade; autorização determina permissões.
D) Autorização dispensa qualquer política de acesso.

### Questão 20

Após um backup completo, foram produzidos vários backups diferenciais. Sem corrupção ou exclusão das cópias, qual conjunto permite restaurar o estado do último diferencial?

A) Somente o último diferencial.
B) O completo e o último diferencial.
C) Todos os diferenciais, sem o completo.
D) O completo e somente o primeiro diferencial.

Responda agora somente com as 20 linhas numeradas, de `01` a `20`, seguidas de hífen e uma letra de A a D.
