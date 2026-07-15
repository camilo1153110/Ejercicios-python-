def analizar_texto(texto):
    print("\n--- ANÁLISIS ---")


    palabras = texto.split()
    print("Palabras:", len(palabras))

   
    print("Caracteres con espacios:", len(texto))
    print("Caracteres sin espacios:", len(texto.replace(" ", "")))

    
    vocales = "aeiouAEIOU"
    contador_vocales = 0
    for letra in texto:
        if letra in vocales:
            contador_vocales += 1
    print("Vocales:", contador_vocales)

    
    print("En mayúsculas:", texto.upper())
    print("En minúsculas:", texto.lower())



while True:
    print("\n=== ANALIZADOR DE TEXTO ===")
    texto = input("Ingresa una frase o texto: ")

    analizar_texto(texto)

    opcion = input("\n¿Desea analizar otro texto? ( si/no): ")
    if opcion.lower() == "no":
        print("Saliendo...")
        break