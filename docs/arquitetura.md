# Arquitetura do Projeto

Este documento descreve a arquitetura do projeto `processos_framework`, que é uma estrutura modular para a execução de processos em Python. O projeto é dividido em várias partes, cada uma responsável por uma funcionalidade específica.

## Estrutura do Projeto

A estrutura do projeto é organizada da seguinte forma:

```
processos_framework
├── src
│   ├── processos
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── crud
│   │   │   ├── __init__.py
│   │   │   ├── base_crud.py
│   │   │   └── sqlite_crud.py
│   │   ├── tratamento
│   │   │   ├── __init__.py
│   │   │   └── tratamento_base.py
│   │   ├── testes
│   │   │   ├── __init__.py
│   │   │   └── testes_io.py
│   │   ├── metodologia
│   │   │   ├── __init__.py
│   │   │   └── metodo_base.py
│   │   ├── relatorio
│   │   │   ├── __init__.py
│   │   │   └── gerador_relatorio.py
│   │   └── modelos
│   │       ├── __init__.py
│   │       └── modelos_base.py
│   └── examples
│       ├── __init__.py
│       └── example_processes.py
├── tests
│   ├── __init__.py
│   ├── test_base_process.py
│   └── test_examples.py
├── docs
│   ├── README.md
│   ├── arquitetura.md
│   └── uso.md
├── diagrams
│   └── class_diagram.puml
├── pyproject.toml
├── requirements.txt
├── setup.cfg
├── .gitignore
└── README.md
```

## Classes Principais

### Classe Base: `Processos`

A classe base `Processos` é a classe pai que contém os atributos e métodos fundamentais para a execução de processos. Os atributos incluem:

- `id_processo`: Identificador único do processo.
- `cron_processo`: Cronograma do processo.
- `status_processo`: Status atual do processo.
- `codigo_status_processo`: Código que representa o status do processo.

Os métodos definidos na classe `Processos` são:

- `buscar_dados()`: Método para buscar dados necessários para o processo.
- `tratar_dados()`: Método para tratar os dados obtidos.
- `testar_entrada()`: Método para testar a entrada de dados.
- `aplicar_metodologia()`: Método para aplicar a metodologia desejada.
- `testar_saida()`: Método para testar a saída do processo.
- `enviar_relatorio()`: Método para enviar relatórios gerados.
- `salvar_dados()`: Método para salvar os dados processados.

### Classes Filhas

Cada uma das classes filhas especializa a classe `Processos` para atender a diferentes necessidades:

- **CRUD**: Implementa operações de busca e persistência de dados.
- **Tratamento**: Realiza o tratamento e a manipulação de dados.
- **Testes**: Realiza testes de entrada e saída.
- **Metodologia**: Aplica metodologias específicas aos dados.
- **Relatório**: Gera e envia relatórios.
- **Modelos**: Define modelos utilizados nos processos.

## Diagrama de Classes

O diagrama de classes do projeto pode ser encontrado no arquivo `diagrams/class_diagram.puml`. Este diagrama ilustra as relações entre as classes e suas hierarquias.

```plantuml
@startuml
class Processos {
    +id_processo
    +cron_processo
    +status_processo
    +codigo_status_processo
    +buscar_dados()
    +tratar_dados()
    +testar_entrada()
    +aplicar_metodologia()
    +testar_saida()
    +enviar_relatorio()
    +salvar_dados()
}

class CRUD {
    +create()
    +read()
    +update()
    +delete()
}

class Tratamento {
    +limpar_dados()
    +normalizar_dados()
}

class Testes {
    +testar_entrada()
    +testar_saida()
}

class Metodologia {
    +aplicar_metodologia()
}

class Relatorio {
    +gerar_relatorio()
    +enviar_relatorio()
}

class Modelos {
    +definir_modelo()
}

Processos <|-- CRUD
Processos <|-- Tratamento
Processos <|-- Testes
Processos <|-- Metodologia
Processos <|-- Relatorio
Processos <|-- Modelos
@enduml
```

## Conclusão

A arquitetura do `processos_framework` é projetada para ser modular e extensível, permitindo que novos processos e funcionalidades sejam facilmente adicionados. Cada componente é responsável por uma parte específica do fluxo de trabalho, promovendo a separação de preocupações e facilitando a manutenção do código.