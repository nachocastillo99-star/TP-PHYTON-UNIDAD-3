import string

def es_palindroma(texto):
    texto = texto.lower()
    for c in string.punctuation + " ":
        texto = texto.replace(c, "")
    return texto == texto[::-1]

frase = input("Ingrese una frase: ")
print(es_palindroma(frase))
