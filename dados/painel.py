"""Base de dados em memória do Observatório Econômico Municipal (OEM).

Cada item da lista é um dicionário com os indicadores básicos de um município.
Em projetos futuros (a partir do Módulo 13), esta estrutura será substituída
por arquivos externos (CSV, Parquet, bancos de dados) lidos com Pandas.
"""

PAINEL_MUNICIPIOS = [
    {
        "nome": "João Pessoa",
        "uf": "PB",
        "regiao": "Nordeste",
        "pib_mi": 22244.0,
        "populacao": 833932,
        "desemprego": 9.8,
    },
    {
        "nome": "Recife",
        "uf": "PE",
        "regiao": "Nordeste",
        "pib_mi": 54970.0,
        "populacao": 1488920,
        "desemprego": 11.2,
    },
    {
        "nome": "Natal",
        "uf": "RN",
        "regiao": "Nordeste",
        "pib_mi": 24186.0,
        "populacao": 751300,
        "desemprego": 10.5,
    },
    {
        "nome": "Belém",
        "uf": "PA",
        "regiao": "Norte",
        "pib_mi": 33467.0,
        "populacao": 1303403,
        "desemprego": 9.1,
    },
    {
        "nome": "São Paulo",
        "uf": "SP",
        "regiao": "Sudeste",
        "pib_mi": 828980.0,
        "populacao": 11451999,
        "desemprego": 7.4,
    },
    {
        "nome": "Porto Alegre",
        "uf": "RS",
        "regiao": "Sul",
        "pib_mi": 81562.0,
        "populacao": 1332845,
        "desemprego": 6.2,
    },
]
