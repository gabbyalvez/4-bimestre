saudaveis = ["Frutas", "Legumes", "Verduras", "Grãos"]
nsaudaveis = ["Frituras", "Massas", "Industriais", "Processados"]

comidas = input("Digite um tipo de comida: ").capitalize()

if comidas in saudaveis:
    print("Esse tipo de comida é saudavel.")
elif comidas in nsaudaveis:
    print("Esse tipo de comida não é saudavel.")
else:
    print("Não existe esse tipo de comida na nossa lista.")

