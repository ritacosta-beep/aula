# OEM Terminal — Observatório Econômico Municipal

Projeto didático da aula de encerramento de **Programação e Análise de Dados com Python** (PPGE/UFPB), demonstrando como organizar um projeto Python modular no VS Code usando **apenas Python puro** (sem bibliotecas externas, sem arquivos e sem DataFrames).

---

## O que este projeto aplica

- **Variáveis, tipos e operadores:** cálculos de PIB per capita e formatação monetária
- **Condicionais e tratamento de erros:** `if/elif/else` e `try/except ValueError`
- **Laços de repetição:** `while` no menu principal e `for` com `enumerate` nos cálculos e tabelas
- **Estruturas de dados:** listas, dicionários, tuplas (retorno múltiplo), conjuntos (`set`) e strings (incluindo gráfico de barras ASCII)
- **Funções e modularização:** separação de responsabilidades em pacotes e `import` entre arquivos

---

## Estrutura de Pastas

```text
projeto/
├── dados/
│   ├── __init__.py
│   └── painel.py          # Base de dados em memória (lista de dicionários)
├── modulos/
│   ├── __init__.py
│   ├── indicadores.py     # Funções puras de cálculo econômico (sem print/input)
│   ├── filtros.py         # Funções de busca, filtro e extração de regiões (set)
│   └── formatacao.py      # Tabelas alinhadas e gráfico de barras ASCII
├── main.py                # Interface principal interativa (menu CLI)
├── .gitignore
└── README.md
```

---

## Como executar no VS Code

1. Clone ou baixe este repositório e abra a pasta no **VS Code** (`File > Open Folder`).
2. Abra o **Terminal integrado** (`Ctrl + '` ou `Terminal > New Terminal`).
3. Execute:

```bash
python3 main.py
```

*(No Windows, use `python main.py` se necessário.)*

---

## Mini-Desafios da Aula (em duplas)

Escolha **uma** melhoria abaixo e implemente respeitando a separação de módulos (não coloque a lógica toda dentro do `main.py`):

1. **Opção A — Alerta de desemprego:** crie `municipios_alerta_desemprego(municipios, limite)` em `modulos/filtros.py` e adicione a opção `6` no menu do `main.py` para listar cidades com desemprego acima do limite informado pelo usuário.
2. **Opção B — Comparador de municípios:** crie `comparar_municipios(m1, m2)` em `modulos/indicadores.py` devolvendo a razão entre os PIBs per capita de dois municípios escolhidos pelo usuário e integre ao menu do `main.py`.

---

## Próximo passo: sua dissertação ou tese

A separação em `dados/`, `modulos/` e `main.py` é a versão em miniatura de uma arquitetura profissional de pesquisa reprodutível. Para estruturar sua dissertação, tese ou artigo científico com pipeline automatizado e templates LaTeX (ABNT), conheça o repositório oficial do LEMA-UFPB:

- **Template Modelo Acadêmico (LEMA-UFPB):** https://github.com/lema-ufpb/template-modelo-academico
