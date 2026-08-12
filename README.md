
# NFe Tax Audit Engine

Motor de auditoria fiscal desenvolvido em Python para análise automatizada de NF-es e identificação de inconsistências tributárias.

O projeto simula uma rotina de Tax Compliance na qual documentos fiscais são processados, submetidos a regras de validação e transformados em indicadores de conformidade e relatórios de auditoria.

## Objetivo

Automatizar a conferência de informações fiscais presentes em NF-es, reduzindo verificações manuais e permitindo identificar inconsistências, quantificar impactos financeiros e gerar evidências para análise tributária.

O projeto foi desenvolvido com foco em situações de revisão fiscal e pré-fechamento, nas quais grandes volumes de documentos precisam ser analisados de forma consistente e rastreável.

## O que o sistema faz

O fluxo da aplicação é:

XML das NF-es
↓
Extração dos dados fiscais
↓
Aplicação das regras de auditoria
↓
Identificação dos achados
↓
Cálculo dos indicadores
↓
Geração do relatório Excel

O sistema consegue processar uma massa de NF-es sintéticas e identificar múltiplas inconsistências dentro de uma mesma nota.

## Regras de auditoria

Atualmente são implementadas as seguintes verificações:

### CFOP — OP001

Validação da compatibilidade entre UF do emitente, UF do destinatário e CFOP.

- Operações internas devem utilizar CFOP iniciado por `5`.
- Operações interestaduais devem utilizar CFOP iniciado por `6`.

### ICMS — ICMS001

Recalcula o valor do ICMS utilizando:

`Base de cálculo × Alíquota`

O valor calculado é comparado com o valor informado no documento.

### CST — CST001

Verifica situações incompatíveis entre CST do ICMS e existência de valor de ICMS.

Exemplo:

- CST `40` com ICMS igual a zero → válido.
- CST `40` com valor de ICMS informado → inconsistência.

### NCM — NCM001

Valida a estrutura básica do NCM utilizado no documento e verifica se o código pertence aos prefixos definidos na massa de regras do projeto.

## Indicadores de auditoria

Após o processamento, o sistema calcula:

- quantidade total de NF-es auditadas;
- quantidade de NF-es com inconsistências;
- percentual de conformidade;
- quantidade de achados por código;
- valor total auditado;
- valor das NF-es com inconsistências.

Exemplo:

```text
=== RESUMO DA AUDITORIA FISCAL ===

NF-es auditadas:           100
NF-es com inconsistências: 63
Conformidade:              37.00%

Valor total auditado:       R$ 4.672.200,00
Valor em NF-es com erro:    R$ 2.442.120,00

=== ACHADOS POR CÓDIGO ===
   code  quantity
ICMS001        55
OP001          18
CST001          1
NCM001          1
```

Os valores acima são provenientes de uma execução da massa sintética e podem variar entre execuções devido à geração aleatória dos documentos.

## Relatório Excel

Ao final da auditoria é gerado:

`data/output/auditoria_fiscal.xlsx`

O relatório possui três abas:

### Resumo

Apresenta os principais indicadores da auditoria.

### Achados por código

Consolida a quantidade de inconsistências encontradas por regra.

### Detalhamento

Apresenta os registros individuais das inconsistências encontradas, permitindo rastrear o documento, contribuinte, valores e regra responsável pelo achado.

## Estrutura do projeto

```text
nfe-tax-audit-engine/
│
├── data/
│   ├── input/
│   ├── output/
│   ├── seeds/
│   └── template/
│
├── src/
│   ├── analytics/
│   ├── generator/
│   ├── parser/
│   ├── reports/
│   ├── rules/
│   ├── utils/
│   └── validators/
│
├── tests/
│   ├── test_operation_rules.py
│   └── test_validator.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Tecnologias

* Python
* Pandas
* OpenPyXL
* XML / ElementTree
* Pytest

## Testes automatizados

O projeto possui testes automatizados utilizando Pytest para validar as principais regras tributárias e o comportamento do mecanismo de validação.

Execução:

```bash
pytest
```

Resultado atual:

```text
10 passed
```

Os testes verificam, entre outros pontos:

* operações internas e interestaduais;
* CFOP incompatível com a operação;
* cálculo correto e incorreto do ICMS;
* NCM válido e inválido;
* CST compatível e incompatível com o ICMS;
* identificação de múltiplas inconsistências na mesma NF-e.

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a auditoria:

```bash
python main.py
```

O sistema irá:

1. gerar a massa sintética de NF-es;
2. processar os XMLs;
3. executar as regras de auditoria;
4. calcular os indicadores;
5. exibir o resumo no terminal;
6. gerar o relatório Excel.

## Dados

Os documentos fiscais utilizados pelo projeto são **sintéticos e destinados exclusivamente a testes e demonstração técnica**.

As regras implementadas representam uma seleção simplificada de verificações fiscais e não constituem um motor completo de apuração tributária ou uma implementação integral da legislação brasileira.

## Próximos passos

Possíveis evoluções do projeto:

* expansão das regras de ICMS;
* validações adicionais de documentos fiscais;
* integração com arquivos SPED;
* análise de grandes volumes de documentos;
* criação de indicadores históricos de conformidade;
* integração com ferramentas de BI;
* armazenamento dos resultados em banco de dados.

## Sobre o projeto

Projeto desenvolvido para aplicação prática de Python, análise de dados e conhecimentos de Tax Compliance na automação de processos de auditoria fiscal.

O objetivo é demonstrar a aplicação de tecnologia na identificação de inconsistências, mensuração de riscos e geração de informações para suporte à análise tributária.
