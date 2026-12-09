"""Funções puras de cálculo de indicadores econômicos.

Regra de ouro: este módulo não faz print() nem input().
Ele apenas recebe dados, calcula e devolve resultados via return.
"""


def calcular_pib_per_capita(pib_mi, populacao):
    """Calcula o PIB per capita em reais (pib_mi em milhões de R$)."""
    if populacao <= 0:
        return 0.0
    return (pib_mi * 1_000_000) / populacao


def classificar_desemprego(taxa):
    """Classifica o nível de desemprego municipal em três faixas."""
    if taxa < 7.0:
        return "Baixo"
    elif taxa <= 10.0:
        return "Moderado"
    else:
        return "Elevado"


def resumo_pib_per_capita(municipios):
    """Retorna uma tupla (media, menor, maior) do PIB per capita do painel."""
    if not municipios:
        return (0.0, 0.0, 0.0)

    valores = []
    for m in municipios:
        valores.append(calcular_pib_per_capita(m["pib_mi"], m["populacao"]))

    media = sum(valores) / len(valores)
    return (media, min(valores), max(valores))
