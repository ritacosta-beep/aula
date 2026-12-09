"""Funções de formatação e exibição visual no terminal."""

from modulos.indicadores import calcular_pib_per_capita, classificar_desemprego


def exibir_tabela(municipios):
    """Imprime uma tabela formatada com os indicadores de cada município."""
    if not municipios:
        print("\nNenhum município encontrado.")
        return

    print(
        f"\n{'#':<3} {'Município':<15} {'UF':<4} {'Região':<10} "
        f"{'PIB/hab (R$)':>14} {'Desemp.':>9}  {'Status'}"
    )
    print("-" * 72)

    for i, m in enumerate(municipios, start=1):
        ppc = calcular_pib_per_capita(m["pib_mi"], m["populacao"])
        status = classificar_desemprego(m["desemprego"])
        print(
            f"{i:<3} {m['nome']:<15} {m['uf']:<4} {m['regiao']:<10} "
            f"{ppc:>14,.2f} {m['desemprego']:>8.1f}%  {status}"
        )


def exibir_grafico_barras(municipios, largura_max=28):
    """Desenha um gráfico horizontal de PIB per capita usando apenas strings."""
    if not municipios:
        print("\nSem dados para o gráfico.")
        return

    valores = []
    for m in municipios:
        valores.append(calcular_pib_per_capita(m["pib_mi"], m["populacao"]))

    maior = max(valores)

    print("\n=== PIB per capita (R$) — Comparativo Visual ===")
    for i, m in enumerate(municipios):
        ppc = valores[i]
        barras = int((ppc / maior) * largura_max) if maior > 0 else 0
        print(f"{m['nome']:<15} | {'█' * barras} R$ {ppc:,.0f}")
