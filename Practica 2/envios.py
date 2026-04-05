
peso = float(input("Ingrese el peso del paquete: "))
zonas_validas = ["local","regional","nacional"]
zona = input(str("ingrese zona de destino:(local/regional,nacional) ")).lower()
costoEnvio = 0
if zona  in zonas_validas: 
    if peso <= 1: 
        if zona.lower() == "local":
            costoEnvio = 500 
        elif zona.lower() == "regional":
            costoEnvio = 1000 
        else:
            costoEnvio = 2000
    elif peso > 1 and peso <= 5: 
        if zona.lower() == "local":
            costoEnvio = 2500 
        elif zona.lower() == "regional":
            costoEnvio = 4500 
        else: 
            costoEnvio = 4500
    else: 
        if zona.lower() == "local":
            costoEnvio = 2000
        elif zona.lower() == "regional":
            costoEnvio = 5000
        else: 
            costoEnvio = 8000  
    print(f"El costo del envio es de: {costoEnvio}$")      
else: 
    print("Zona de destino invalida.")       


#### implementar con diccionarios ------> 



costo_destino = {
    "local":[500,1000,2000],
    "regional":[1000,2500,4500],
    "nacional":[2000,5000,8000]
}

if zona in costo_destino:
    if peso <= 1:
        costoEnvio = costo_destino[zona][0]
    elif  peso <= 5: 
        costoEnvio = costo_destino[zona][1]
    else: 
        costoEnvio = costo_destino[zona][2]

    print(f"El costo del envio es de: {costoEnvio} $")
else:
    print("Zona de destino invalida.")