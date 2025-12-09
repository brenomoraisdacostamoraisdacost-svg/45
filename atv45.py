soma = 0
for i in range(5):
     temperatura = float(input("Informe a temperatura do servidor: "))
     soma += temperatura
print(f"A média das temperaturas é: {soma/5:.2f}")