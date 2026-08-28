# Automação de Otimização de Processos de Atendimento

## Visão Geral

Este projeto automatiza o processamento de solicitações de clientes em um serviço de hospedagem/pousada. Ele lê mensagens reais de clientes, extrai informações-chave (categoria, urgência e número de diárias) e aplica regras de negócio para gerar um relatório estruturado que prioriza o atendimento.

## O Problema que Ele Resolve

Em operações de atendimento, as solicitações de clientes chegam por diversos canais e em formatos livres. Sem automação, cada mensagem exige:

- Leitura manual para entender o assunto (reserva, reclamação, dúvida, cancelamento).
- Classificação manual da urgência.
- Cálculo manual de valores (diárias).
- Priorização manual — correndo o risco de perder reclamações urgentes em meio à fila.

Esse processo é lento, propenso a erro humano e resulta em **tempos de resposta longos e inconsistentes**, prejudicando a satisfação do cliente.

## Como a Automação Otimiza o Tempo de Resposta

1. **Processamento em lote**: Todas as solicitações são processadas de uma vez em segundos, em vez de serem avaliadas uma a uma manualmente.
2. **Extração automática de dados**: A função `extrair_informacoes()` identifica a categoria e o número de diárias diretamente do texto, eliminando a digitação manual.
3. **Aplicação de regras de negócio**:
   - Reservas → cálculo automático do valor total (R$ 250/dia).
   - Urgência alta → marcação como `prioritario: true`.
4. **Ordenação inteligente**: O relatório coloca automaticamente as solicitações prioritárias no topo, garantindo que o atendente responda primeiro aos casos críticos.
5. **Saída padronizada**: O `relatorio_processado.json` alimenta diretamente sistemas de fila, dashboards ou planilhas, reduzindo o tempo de organização dos dados.

**Resultado**: de minutos/horas de trabalho manual para **poucos segundos de execução automatizada**, com maior consistência e menor chance de erro.

## Estrutura do Projeto

```
.
├── solicitacoes.json          # Entrada: mensagens de clientes
├── app.py                     # Script de processamento
├── relatorio_processado.json  # Saída: relatório estruturado e priorizado
└── README.md                  # Este arquivo
```

## Arquivos de Entrada e Saída

### `solicitacoes.json` (entrada)

Cada solicitação possui os campos:

| Campo | Descrição |
|-------|-----------|
| `id` | Identificador único |
| `tipo` | Categoria informada (reserva, reclamacao, duvida, cancelamento) |
| `cliente` | Nome do cliente |
| `data` | Data da solicitação |
| `mensagem` | Texto real da mensagem do cliente |
| `urgencia` | Nível de urgência (alta, media, baixa) |

### `relatorio_processado.json` (saída)

Cada solicitação processada inclui os campos adicionais:

| Campo | Descrição |
|-------|-----------|
| `categoria` | Categoria extraída |
| `numero_diarias` | Número de diárias identificadas |
| `valor_total` | Valor da reserva (R$ 250 × diárias) ou `null` |
| `prioritario` | `true` se a urgência for alta |

## Regras de Negócio

- **Reserva**: o campo `valor_total` é calculado como `R$ 250 × número de diárias`.
- **Urgência alta**: a solicitação é marcada como `prioritario: true` e fica no topo do relatório.
- **Não-reservas** (reclamação, dúvida, cancelamento): `valor_total` fica `null` e `numero_diarias` como `0`.

## Instruções de Execução

### Pré-requisitos

- Python 3.x instalado (desenvolvido e testado com Python 3.13).
- Sem dependências externas — usa apenas a biblioteca padrão (`json`, `os`).

### Passo a passo

1. Clone ou copie os arquivos do projeto para um diretório.
2. (Opcional) Edite `solicitacoes.json` para incluir suas próprias mensagens de clientes.
3. Execute o script:

   ```bash
   python app.py
   ```

4. O resultado será gravado em `relatorio_processado.json` no mesmo diretório.

### Exemplo de saída esperada

Ao processar o arquivo de exemplo, o relatório terá a reclamação urgente no topo (prioritária) e a reserva de 3 dias com valor total de R$ 750,00.

## Prompts Utilizados

Os "prompts" referem-se aos itens processados no arquivo `solicitacoes.json`, que simulam as mensagens que seriam enviadas a um modelo de IA. Os quatro exemplos cobrem as situações mais comuns:

1. **Reserva** — Mariana solicita reserva de 3 dias para duas pessoas e pergunta disponibilidade/valor.
2. **Reclamação urgente** — Carlos reporta chuveiro quebrado pedindo resolução imediata (urgência alta).
3. **Dúvida** — Fernanda pergunta sobre horários de check-in, documentos e políticas de cancelamento.
4. **Cancelamento** — João precisa cancelar a reserva e pergunta sobre taxas e reembolso.

> **Nota**: A implementação atual usa uma função de extração local (`extrair_informacoes`) como simulação de IA. Para integrar um modelo real (ex.: OpenAI, Google Gemini), basta substituir essa função por uma chamada à API do provedor, mantendo a mesma interface.

## Licença

Projeto de demonstração livre para uso e modificação.
