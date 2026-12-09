"""Funções de filtragem, busca e extração de categorias do painel."""


def listar_regioes(municipios):
    """Usa conjunto (set) para extrair as regiões únicas em ordem alfabética."""
    regioes = set()
    for m in municipios:
        regioes.add(m["regiao"])
    return sorted(regioes)


def filtrar_por_regiao(municipios, regiao):
    """Retorna uma lista com os municípios pertencentes à região informada."""
    alvo = regiao.strip().lower()
    resultado = []
    for m in municipios:
        if m["regiao"].lower() == alvo:
            resultado.append(m)
    return resultado


def buscar_municipio(municipios, termo):
    """Busca o primeiro município cujo nome contenha o termo informado."""
    alvo = termo.strip().lower()
    if not alvo:
        return None

    for m in municipios:
        if alvo in m["nome"].lower():
            return m
    return None
