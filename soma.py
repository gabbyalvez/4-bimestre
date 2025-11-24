soma = 0      #variavel que guarda a soma acumulada
cont = 0      #contador de quantos numeros ja pedimos

while cont < 5:     #repetir 5 vezes 
    numero = float(input("Digite um numero: "))      #lê o numero
    soma += numero      #soma = soma + numero
    cont += 1     #aumenta o contador

print("Soma final: ", soma)
