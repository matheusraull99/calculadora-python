# Calculadora Python

> 🟢 Júnior — Calculadora CLI com 4 operações e histórico

## Diagrama

```mermaid
flowchart TD
    A([Início]) --> B[Menu]
    B --> C{Opção}
    C -->|1| D[Ler a, op, b]
    D --> E{Div por zero?}
    E -->|Sim| F[Erro] --> B
    E -->|Não| G[Calcular] --> H[Salvar histórico] --> B
    C -->|2| I[Mostrar histórico] --> B
    C -->|3| J([Sair])
```

## Tecnologias

- Python 3.11+

## Como usar

```bash
python main.py
```

## Estrutura

```
calculadora-python/
└── main.py
```
