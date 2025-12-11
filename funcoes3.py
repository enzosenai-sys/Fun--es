def aplicar_desconto(valor, desconto):
    return valor - (valor * (desconto / 100))

def calcular_total(valor, frete):
    return valor + frete

def formatar_moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")
    