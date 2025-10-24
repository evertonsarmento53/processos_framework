# Processos Framework

## Descrição

O **Processos Framework** é uma estrutura modular desenvolvida em Python para gerenciar e executar processos complexos de forma organizada e eficiente. Este framework é projetado para facilitar a busca, tratamento, teste e geração de relatórios de dados, permitindo que os desenvolvedores se concentrem na lógica de negócios.

## Estrutura do Projeto

A estrutura do projeto é organizada em várias pastas, cada uma contendo módulos específicos para diferentes funcionalidades:

- **src/processos**: Contém as classes principais e submódulos do framework.
  - **crud**: Implementações de operações CRUD (Create, Read, Update, Delete).
  - **tratamento**: Classes para tratamento de dados.
  - **testes**: Classes para testes de entrada e saída.
  - **metodologia**: Implementações de metodologias aplicáveis aos processos.
  - **relatorio**: Geração de relatórios.
  - **modelos**: Definições de modelos utilizados nos processos.

- **src/examples**: Exemplos de como utilizar o framework, incluindo implementações de processos como `calcular_pnl`, `calcular_var`, e `buscar_curva_futura`.

- **tests**: Contém testes unitários para garantir a funcionalidade do framework.

- **docs**: Documentação do projeto, incluindo arquitetura e instruções de uso.

- **diagrams**: Diagramas UML que representam a estrutura do projeto.

## Funcionalidades

O framework oferece as seguintes funcionalidades principais:

- **Busca/Persistência de Dados (CRUD)**: Implementações para manipulação de dados.
- **Tratamento de Dados**: Métodos para processar e limpar dados.
- **Testes de Entrada/Saída**: Ferramentas para validar a integridade dos dados.
- **Aplicação de Metodologia**: Implementação de metodologias específicas para análise de dados.
- **Envio de Relatório**: Geração e envio de relatórios com resultados dos processos.
- **Modelos**: Estruturas de dados que representam as entidades do domínio.

## Como Usar

Para utilizar o framework, você deve importar os módulos necessários e instanciar as classes conforme necessário. Consulte a documentação em `docs/uso.md` para exemplos detalhados de uso.

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests para melhorias e correções.

## Licença

Este projeto está licenciado sob a MIT License - consulte o arquivo LICENSE para mais detalhes.