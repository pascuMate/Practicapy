abcedario = list("ABCDEFGHIJKMNÑLOPQRSTUVWXYZ")

#pedimos el ingreso de mensaje

mensaje = input("Ingrese el mensaje que desea cifrar: ")

#pedimos el desplazamiento 

d = int(input("Ingrese el numero de desplazamiento: "))

nuevo_mensaje = ""

for letra in mensaje: 
    
    if not letra.isalpha():
        nuevo_mensaje += letra
        continue
    
    es_mayus = letra.isupper() #booleano si es mayuscula 
    letra = letra.upper() #trabajamos con mayusculas 
    indice = abcedario.index(letra)
    nuevo_indice = (indice+d) % len(abcedario) #el modulo nos mantiene en rango si ingreso un desplazamiento alto
    
    #mantenemos el formato 
    nueva_letra = abcedario[nuevo_indice]

    if not es_mayus: #es minuscula
        nueva_letra = nueva_letra.lower()

    nuevo_mensaje += nueva_letra
    
print(f"El mensaje cifrado: {nuevo_mensaje}")   




        