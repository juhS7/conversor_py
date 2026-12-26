import requests

MOEDAS_FIAT = ["USD", "BRL", "EUR", "CNY", "JPY", "KRW", "TWD", "GBP"]

def buscar_cotacoes_fiat(base="USD"):
    url = f"https://open.er-api.com/v6/latest/{base.upper()}"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    dados = resp.json()
    return {m: dados["rates"] [m] for m in MOEDAS_FIAT if m in dados ["rates"]}

def buscar_cotacao_btc(vs_moedas=MOEDAS_FIAT):
    ids_query = ",".join(m.lower() for m in vs_moedas)
    url = f"https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies={ids_query}"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.json() .get("bitcoin", {})


def converter_moeda(valor, origem, destino, taxas_usd, cotacoes_btc=None):
    origem = origem.upper()
    destino = destino. upper()

    if origem == destino:
        return float(valor)

    if origem == "BTC":
        preco_btc_destino = (cotacoes_btc or {}) .get(destino.lower())
        if preco_btc_destino is None:
            raise ValueError(f"Cotação de BTC para {destino} indisponível.")
        return valor * preco_btc_destino

    if destino == "BTC":
        preco_btc_origem = (cotacoes_btc or {}) .get(origem.lower())
        if preco_btc_origem is None or preco_btc_origem == 0:
            raise ValueError(f"Cotação de BTC para {origem} indisponível")
        return valor / preco_btc_origem
    if origem not in taxas_usd or destino not in taxas_usd:
        raise ValueError("Moeda fidunciártia não encontrada nas taxas carregadas.")

    valor_em_usd = valor / taxas_usd[origem]
    return valor_em_usd * taxas_usd[destino]

