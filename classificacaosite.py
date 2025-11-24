site = input("Digite o link de um site: ")

if site.startswith("https:/"):
    print("O site é seguro!")
else:
    print("É um site arriscado!")