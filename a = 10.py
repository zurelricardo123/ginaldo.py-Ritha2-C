a = 10
b = 20
c = 30

soma = a + b + c

print("A soma é:", soma) 


salario = 750
aumento = salario * 0.15
novo_salario = salario + aumento

print("Salário com aumento:", novo_salario)


salario = float(input("Digite o salário: "))

if salario > 1200:
    print("Deve pagar imposto")
else:
    print("Não deve pagar imposto")

    num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

soma = num1 + num2

print("A soma é:", soma)

preco = float(input("Digite o preço da mercadoria: "))
percentual = float(input("Digite o percentual de desconto: "))

desconto = preco * (percentual / 100)
preco_final = preco - desconto

print("Valor do desconto:", desconto)
print("Preço a pagar:", preco_final)