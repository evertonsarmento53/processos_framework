# Processos Framework

## Descrição

O **Processos Framework** é uma estrutura modular desenvolvida em Python para gerenciar e executar processos de forma eficiente. Este framework é projetado para facilitar a busca, tratamento, teste e geração de relatórios de dados, permitindo que os desenvolvedores se concentrem na lógica de negócios sem se preocupar com a implementação de baixo nível.

## Estrutura do Projeto

O projeto é organizado em várias pastas, cada uma contendo módulos específicos para diferentes funcionalidades:

- **src/processos**: Contém as classes principais que representam os processos.
  - **crud**: Implementações de operações CRUD (Create, Read, Update, Delete).
  - **tratamento**: Classes para tratamento de dados.
  - **testes**: Classes para testes de entrada e saída.
  - **metodologia**: Classes para aplicação de metodologias.
  - **relatorio**: Classes para geração de relatórios.
  - **modelos**: Classes que definem modelos utilizados nos processos.

- **src/examples**: Exemplos de implementação de processos, como `calcular_pnl`, `calcular_var`, e `buscar_curva_futura`.

- **tests**: Contém testes unitários para as classes e exemplos do framework.

- **docs**: Documentação do projeto, incluindo arquitetura e instruções de uso.

- **diagrams**: Diagramas do projeto, incluindo o diagrama de classes em PlantUML.

## Funcionalidades

O framework oferece as seguintes funcionalidades principais:

- **Busca/Persistência de Dados (CRUD)**: Implementações para manipulação de dados.
- **Tratamento de Dados**: Métodos para processar e transformar dados.
- **Testes de Entrada/Saída**: Ferramentas para validar a integridade dos dados.
- **Aplicação de Metodologia**: Estruturas para aplicar diferentes metodologias de análise.
- **Envio de Relatório**: Geração e envio de relatórios baseados nos dados processados.
- **Modelos**: Definição de modelos que podem ser utilizados em diferentes processos.

## Instalação

Para instalar as dependências do projeto, utilize o seguinte comando:

```
pip install -r requirements.txt
```

## Uso

Para utilizar o framework, você pode importar as classes necessárias e instanciar os processos desejados. Consulte a documentação em `docs/uso.md` para exemplos detalhados de uso.

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests para melhorias e correções.

## Licença

Este projeto está licenciado sob a MIT License - veja o arquivo [LICENSE](LICENSE) para mais detalhes.