"""Interface principal (CLI) do OEM Terminal — Observatório Econômico Municipal.

Ponto de entrada da aplicação: coordena o menu interativo, valida entradas
do usuário e delega cálculos, filtros e formatação para os módulos internos.
"""

from dados.painel import PAINEL_MUNICIPIOS
from modulos.filtros import buscar_municipio, filtrar_por_regiao, listar_regioes
from modulos.formatacao import exibir_grafico_barras, exibir_tabela
from modulos.indicadores import calcular_pib_per_capita, resumo_pib_per_capita


def cadastrar_municipio(municipios):
    """Solicita os dados de um novo município e adiciona à lista em memória."""
    print("\n--- Cadastrar Novo Município ---")
    try:
        nome = input("Nome: ").strip().title()
        uf = input("UF (ex: PB): ").strip().upper()
        regiao = input("Região (ex: Nordeste): ").strip().title()
        pib_mi = float(input("PIB (em milhões de R$): "))
        populacao = int(input("População: "))
        desemprego = float(input("Taxa de desemprego (%): "))
    except ValueError:
        print("Erro: digite valores numéricos válidos para PIB, população e desemprego.")
        return

    if not nome or not uf or not regiao:
        print("Erro: nome, UF e região não podem ficar em branco.")
        return

    municipios.append(
        {
            "nome": nome,
            "uf": uf,
            "regiao": regiao,
            "pib_mi": pib_mi,
            "populacao": populacao,
            "desemprego": desemprego,
        }
    )
    print(f"'{nome} ({uf})' adicionado ao painel!")


def exibir_menu():
    """Mostra as opções disponíveis no OEM Terminal."""
    print("\n============================================")
    print("  OEM TERMINAL — Observatório Econômico")
    print("============================================")
    print("1 - Ver painel completo")
    print("2 - Filtrar por região")
    print("3 - Buscar município e ver detalhes")
    print("4 - Resumo estatístico + Gráfico de barras")
    print("5 - Cadastrar novo município")
    print("0 - Sair")


def executar():
    """Loop principal da interface interativa."""
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            exibir_tabela(PAINEL_MUNICIPIOS)

        elif opcao == "2":
            regioes = listar_regioes(PAINEL_MUNICIPIOS)
            print("Regiões disponíveis:", ", ".join(regioes))
            escolha = input("Digite a região: ")
            filtrados = filtrar_por_regiao(PAINEL_MUNICIPIOS, escolha)
            exibir_tabela(filtrados)

        elif opcao == "3":
            termo = input("Digite o nome (ou parte do nome): ")
            m = buscar_municipio(PAINEL_MUNICIPIOS, termo)
            if m is None:
                print("Município não encontrado.")
            else:
                ppc = calcular_pib_per_capita(m["pib_mi"], m["populacao"])
                print(f"\n{m['nome']} ({m['uf']}) — {m['regiao']}")
                print(f"PIB per capita: R$ {ppc:,.2f} | Desemprego: {m['desemprego']:.1f}%")

        elif opcao == "4":
            media, menor, maior = resumo_pib_per_capita(PAINEL_MUNICIPIOS)
            print(
                f"\nMédia: R$ {media:,.2f} | "
                f"Menor: R$ {menor:,.2f} | "
                f"Maior: R$ {maior:,.2f}"
            )
            exibir_grafico_barras(PAINEL_MUNICIPIOS)

        elif opcao == "5":
            cadastrar_municipio(PAINEL_MUNICIPIOS)

        elif opcao == "0":
            print("Encerrando OEM Terminal. Até a próxima pesquisa!")
            break

        else:
            print("Opção inválida. Tente de 0 a 5.")


if __name__ == "__main__":
    executar()
