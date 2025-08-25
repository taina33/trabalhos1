"""3)Faça um programa que calcule o desconto de uma compra feita em uma loja.
O programa deve ler o valor das compras e calcular o valor do desconto obedecendo os seguintes percentuais:

2% de desconto se a compra for menor ou igual que R$2.000,00;
3% de desconto se a compra for maior que R$ 2.000,00 e menor ou igual a R$ 3.000,00;
5% de desconto se for maior que R$ 3.000,00 e menor ou igual a R$ 5.000,00;
10% de desconto para compras acima de R$ 5.000,00.

O programa deverá exibir o valor da compra, o valor do desconto e o total a pagar.
"""

#programa para calcular o desconto de uma compra:

# entrada : valor da compra
valor_compra = float(input("digite o valor da compra: R$ "))

# determinação do percentual de desconto
if valor_compra <= 2000:
    desconto_percentual = 2
elif valor_compra <= 3000:
    desconto_percentual = 3
elif valor_compra <= 5000:
    desconto_percentual = 5
else:
    desconto_percentual = 10

#cálculo do valor de desconto e total a pagar
valor_desconto = (desconto_percentual / 100) * valor_compra
total_pagar = valor_compra - valor_desconto

# exibição dos resultados
print("\n-----RESUMO DA COMPRA-----")
print(f"valor da compra: R$ {valor_compra:.2f}")
print(f"Desconto Aplicado:{desconto_percentual}%")
print(f"Valor do desconto: R${valor_desconto:.2f}")
print(f"Total a pagar: R${total_pagar:.2f}")