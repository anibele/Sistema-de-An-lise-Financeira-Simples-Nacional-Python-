# Sistema de Análise Financeira - Simples Nacional (Python)

Este projeto é uma aplicação em Python desenvolvida para automatizar a listagem de contas contábeis e o cálculo de indicadores financeiros estruturados. O sistema processa dados diretamente de uma aba específica do Excel ("Simples Nacional"), classifica as contas de forma sequencial e calcula resultados estratégicos através de fatiamento de blocos, respeitando os sinais nativos da planilha.

# Funcionalidades

* Processamento Direto de Excel: Lê dados contábeis da aba específica Simples Nacional de arquivos .xlsx.
* Classificação Estruturada: Classifica as contas contábeis de acordo com a numeração estrita das linhas em:
  - Receita
  - Custo
  - Despesa
* Tratamento de Dados: Converte os dados financeiros para formato numérico e remove automaticamente linhas vazias ou títulos.
* Cálculo Financeiro por Blocos:
  - Receita Líquida (Itens 1 ao 4)
  - Margem de Contribuição (Itens 5 e 6)
  - Resultado Operacional (Do Item 7 até o fim da planilha)
  - Taxa de Rentabilidade (%) baseada no Faturamento Bruto.

# Pré-requisitos

Para executar este projeto, você precisará do Python instalado e da biblioteca pandas, utilize:
pip install pandas openpyxl

# Estrutura de Arquivos
Para que o programa funcione corretamente, os arquivos devem estar organizados da seguinte forma:
 - main.py: Script principal do sistema.
 - Arquivos Lista de Contas - Alunos.xlsx: Base de dados original contendo a aba 'Simples Nacional'.

# Lógica de Decomposição Funcional
O projeto foi desenvolvido utilizando decomposição funcional, onde cada função possui uma única responsabilidade:

* carregar_e_classificar_dados
Realiza a leitura do Excel na aba correta, limpa valores inválidos, filtra apenas as colunas essenciais e aplica a classificação (receita, custo ou despesa) baseando-se estritamente no número de cada item.

* calcular_e_mostrar_indicadores
Aplica a lógica de fatiamento matemático de listas ([inicio:fim]) para isolar e somar cada bloco financeiro. Aproveita os sinais negativos originais do arquivo para deduzir custos/despesas e exibe na tela os resultados da Receita Líquida, Margem, Resultado Operacional e Rentabilidade.

* mostrar_lista_contas
Exibe de forma limpa e organizada no terminal a listagem de todas as contas processadas com:
  - nome da conta
  - classificação atribuída
  - valor monetário formatado

# menu
Controla a navegação principal do sistema utilizando um menu interativo no terminal.
Menu de Opções
- Opção 1 — Mostrar Classificação e Valores
Exibe no terminal:
nome da conta contábil
classificação atribuída (receita, custo ou despesa)
valor correspondente formatado em R$

- Opção 2 — Calcular Indicadores Financeiros
Mostra no terminal o resumo executivo:
valor da Receita Líquida
valor da Margem de Contribuição
valor do Resultado Operacional
porcentagem de Rentabilidade do negócio

- Opção 3 — Sair
Encerra a execução do sistema.

# Imagens do projeto
## Menu Principal
![Menu](./prints%20do%20projeto/1.png)

## Mostrar Classificação e Valores (Opção 1)
![Classificação](./prints%20do%20projeto/2.png)

## Calcular Indicadores Financeiros (Opção 2)
![Indicadores](./prints%20do%20projeto/3.png)

## Arquivo xlsx / Excel Base
![Base](./prints%20do%20projeto/4.png)
