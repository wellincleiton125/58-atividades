texto = str(input("Digite uma frase: ")).split()
print(f"A menor palavra é: {min(texto,key=len)} e à maior palavra é: {max(texto,key=len)}")
