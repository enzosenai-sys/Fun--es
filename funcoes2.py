def calcular_total(valor, frete):
    return valor + frete

def formatar_moeda(valor):
    return f"R${valor:,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")

