import funções

valor = float(input("digite o valor da compra: R$").replace (',', '.'))
desconto = float(input("digite o valor do desconto: R$ ").replace (',', '.'))

valor_final = funções.aplicar_desconto(valor, desconto)

print("valor final:", funções.formatar_moeda(valor_final))
