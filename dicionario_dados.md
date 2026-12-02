# Dicionário dos dados

## Unidades e recortes

| Unidade | Definição | Arquivo principal |
|---|---|---|
| Participante | Uma opção de chatbot ou configuração de API registrada | `ranking.csv` |
| Aplicação | Um participante recebendo um instrumento de 20 questões em uma rodada | `aplicacoes.csv` |
| Item respondido | Uma alternativa referente a uma questão de uma aplicação | `resultados.csv` |
| Tentativa técnica | Uma requisição ou ocorrência de execução registrada | `tentativas.csv` |
| Questão | Um item de um instrumento, identificado por teste e número | `questoes.csv` |

O banco completo contém 34 aplicações, 680 posições de itens e 52 registros de tentativas. O recorte principal aplica `analise_principal=1` e `incluido_analise=1`: 28 opções por teste somadas, 25 aplicações completas e 500 itens avaliados. Isso representa 15 opções distintas iniciais, e não 28 modelos distintos. O Teste 2 inicial é preservado, mas não somado à rodada ampliada como repetição independente.

## Campos centrais

| Campo | Significado |
|---|---|
| `experimento` | Identificador da rodada: `coleta-01`, `teste-02` ou `teste-02-ampliado` |
| `teste_id`, `teste` | Instrumento 1 ou 2; cada instrumento tem 20 questões |
| `rodada` | Distingue execução original, inicial e ampliada |
| `analise_principal` | Marca a rodada escolhida para o recorte principal |
| `incluido_analise` | Indica inclusão da aplicação; observar também o campo anterior |
| `motivo_exclusao_analise` | Justificativa de exclusão quando existente |
| `participante_id` | Identificador estável da opção/configuração |
| `participante`, `nome_curto` | Nome registrado e rótulo de exibição |
| `modalidade` | API ou Web/manual |
| `modelo_identificado`, `modelo_documentado` | Identificação fornecida pela API ou registrada pelo usuário; pode ser desconhecida |
| `modelo_solicitado`, `modelo_retornado` | Nomes registrados na requisição e na resposta da API |
| `plano` | Condição de acesso registrada; o acesso manual gratuito foi informado pelo usuário |
| `repeticao`, `tentativa` | Identificadores de execução; não tratar automaticamente como observações independentes |
| `modo_raciocinio_pesquisa` | Modo registrado na interface, quando conhecido |
| `questao_id` | Número dentro do teste; a chave da questão inclui `teste_id` |
| `categoria` | Uma das cinco matérias |
| `dificuldade` | Classificação estimada pelo organizador, sem calibração empírica |
| `alternativa_extraida` | A, B, C ou D lida da resposta bruta |
| `gabarito` | Alternativa correta do instrumento correspondente |
| `acerto` | 1: correto; 0: incorreto; vazio: não avaliado |
| `status_item` | Situação de avaliação do item |
| `acertos` | Total de itens corretos da aplicação, vazio sem resposta avaliada |
| `itens_avaliados`, `itens_nao_avaliados` | Quantidades de itens com e sem pontuação |
| `itens_previstos` | 20 por aplicação |
| `percentual_acertos` | Taxa na escala de 0 a 100, calculada sobre itens avaliados |
| `resposta_completa` | 1 quando a aplicação fornece os 20 itens avaliáveis; 0 em caso contrário |
| `status` | Situação da aplicação ou tentativa; não converter falha em resposta incorreta |
| `tempo_aplicacao_s`, `duracao_s` | Duração registrada em segundos; ausência não é duração zero |
| `inicio_utc`, `fim_utc` | Instantes da requisição registrados em UTC |
| Campos com `local` | Horários convertidos para America/Sao_Paulo |
| `data_hora_coleta` | Momento de coleta registrado na origem, inclusive manual |
| `http_status`, `codigo_erro`, `mensagem_provedor` | Diagnóstico técnico registrado; interpretar o conjunto |
| `limite_tokens_saida` | Limite de saída da chamada; inclui orçamento relevante ao raciocínio conforme a API |
| `resposta_bruta` | Texto preservado antes da extração de alternativas |
| `fonte`, `item_origem` | Referência da questão, detalhada nos arquivos de gabarito |
| `prompt_sha256`, `arquivo_sha256`, `bloco_sha256` | Hashes de rastreabilidade dos registros e instrumentos |
| `verificacao_prompt`, `normalizacoes`, `observacoes` | Documentação das verificações, ajustes de leitura e limitações |
| `formato_conforme` | Campo da coleta; escapes ou cópia manual podem alterar o formato. Não é prova isolada de descumprimento pelo chatbot |

## Arquivos de resumo

`resumo_testes.csv` contém totais e cobertura; `por_materia.csv` e `por_questao.csv` agregam apenas itens efetivamente avaliados do recorte principal; `comparacao_pareada.csv` contém os 12 participantes completos em ambos os testes; `disponibilidade.csv` resume tentativas por configuração e rodada. Os nomes completos dos campos constam no cabeçalho de cada CSV e os cálculos estão no notebook.

## Fontes para o Tableau

| Arquivo | Conteúdo | Cálculo de acerto |
|---|---|---|
| `tableau_desempenho.csv` | 500 itens principais avaliados | `AVG([acerto])` |
| `tableau_cobertura.csv` | 28 aplicações/opções principais, incluindo ausências | Contar aplicações e somar `resposta_completa` |
| `tableau_tentativas_teste2.csv` | Tentativas da rodada ampliada | Analisar status; não calcular notas aqui |
| `tableau_resumo_publicacao.csv` | 125 linhas de aplicação×matéria e três ausências | `SUM([Acertos])/SUM([Itens])` |
| `tableau_disponibilidade_resumo.csv` | Dois casos de sobrecarga do Teste 2 ampliado | Contagens de falhas e conclusões, sem probabilidade inferida |

No resumo de publicação, `Aplicacao` é a chave teste+participante. Conte aplicações com `COUNTD`, pois cada aplicação completa aparece cinco vezes. `Acertos` e `Itens` ficam vazios nas três ausências. Não una fisicamente tentativas aos itens: isso pode multiplicar linhas e distorcer resultados.
