import funcoes2

valor = float(input("Digite o valor da compra: R$ "))
frete = float(input("Digite o valor do frete: R$ "))

total = funcoes2.calcular_total(valor, frete)

print("Valor total com frete:", funcoes2.formatar_moeda(total))