# Calculadora de Juros em Python

Funções em Python para calcular juros simples, juros compostos e a diferença entre os dois, com **testes automatizados em pytest**.
Atividade do curso Técnico em Desenvolvimento de Sistemas do SENAI, em 2025.

## Funções

| Função | O que calcula |
|---|---|
| `calcular_juros_simples(capital, taxa, anos)` | Montante com juros simples |
| `calcular_juros_compostos(capital, taxa, anos)` | Juros e montante com juros compostos |
| `calcular_diferenca_juros(capital, taxa, anos)` | Diferença entre o montante composto e o simples |

As funções validam a entrada: valores negativos geram `ValueError` e valores que não são números geram `TypeError`.

## Testes

Os testes ficam na pasta `tests/` e usam `parametrize` para cobrir vários cenários válidos e casos de erro.

```
pip install pytest pytest-html pytest-cov
python -m pytest
```

Relatório em HTML e cobertura de código:

```
python -m pytest --html=calculo_diferenca_juros/tr.html
python -m pytest --cov=. --cov-report=html
```

## Tecnologias

Python · pytest · pytest-html · pytest-cov
