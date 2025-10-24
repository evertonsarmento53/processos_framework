# Uso do Processos Framework

Este documento fornece instruções sobre como utilizar o framework de processos desenvolvido. O framework é projetado para facilitar a execução de processos que envolvem busca, tratamento, testes, aplicação de metodologias, geração de relatórios e modelos.

## Estrutura do Projeto

O projeto é organizado em várias pastas, cada uma contendo módulos específicos:

- **src/processos**: Contém as classes principais do framework.
- **src/examples**: Exemplos de implementação de processos.
- **tests**: Testes unitários para garantir a funcionalidade do framework.
- **docs**: Documentação do projeto.
- **diagrams**: Diagramas de classe e outros diagramas relevantes.

## Classes Principais

### Classe Base: `Processos`

A classe `Processos` é a classe base que contém os seguintes atributos e métodos:

#### Atributos

- `id_processo`: Identificador único do processo.
- `cron_processo`: Cronograma do processo.
- `status_processo`: Status atual do processo.
- `codigo_status_processo`: Código que representa o status do processo.

#### Métodos

- `buscar_dados()`: Método para buscar dados necessários para o processo.
- `tratar_dados()`: Método para tratar os dados obtidos.
- `testar_entrada()`: Método para testar a entrada de dados.
- `aplicar_metodologia()`: Método para aplicar a metodologia desejada.
- `testar_saida()`: Método para testar a saída do processo.
- `enviar_relatorio()`: Método para enviar relatórios gerados.
- `salvar_dados()`: Método para salvar os dados processados.

### Classes Filhas

Cada uma das classes filhas herda da classe `Processos` e implementa funcionalidades específicas:

- **CRUD**: Implementa operações de busca e persistência de dados.
- **Tratamento**: Realiza o tratamento dos dados.
- **Testes**: Realiza testes de entrada e saída.
- **Metodologia**: Aplica metodologias específicas.
- **Relatório**: Gera relatórios a partir dos dados processados.
- **Modelos**: Define modelos utilizados nos processos.

## Exemplos de Uso

Para utilizar o framework, você pode instanciar uma das classes filhas e chamar os métodos conforme necessário. Aqui estão alguns exemplos:

```python
from src.processos.exemplo_processes import CalcularPNL

processo = CalcularPNL(id_processo=1, cron_processo='diário')
processo.buscar_dados()
processo.tratar_dados()
processo.aplicar_metodologia()
processo.enviar_relatorio()
```

## Conclusão

O Processos Framework é uma ferramenta poderosa para gerenciar e executar processos complexos de forma organizada e eficiente. Consulte a documentação adicional para mais detalhes sobre cada módulo e suas funcionalidades.