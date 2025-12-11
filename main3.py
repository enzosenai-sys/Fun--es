import funcoes3

print(" === MENU DE OPERAÇÕES DE CAIXA ===")
print("1 - Aplicar desconto")
print("2 - Somar frete")
op = input("Escolha a operação (1/2)")

valor = float(input("Informe o valor do produto: R$ "))

if op == "1":
    desconto = float(input("Informe o desconto (%): "))
    resultado = funcoes3.aplicar_desconto(valor, desconto)
    print("Valor total com frete:", funcoes3.formatar_moeda(resultado))

elif op =="2":
    frete = float(input("Informe o valor do frete: R$ "))
    resultado = funcoes3.calcular_total(valor, frete)
    print("Valor total com frete:", funcoes3.formatar_moeda(resultado))

else:
    print("Opção invalida!")