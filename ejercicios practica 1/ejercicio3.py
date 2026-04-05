#Crea un programa que solicite al usuario un número y muestre su tabla de multiplicar
#del 1 al 10 utilizando un bucle for

numero = int(input("Ingrese un numero:"))
for i in range(1,11): 
    multiplacion = numero * i 
    print(multiplacion)




#mejor formato  

numero = int(input("Ingrese un numero: "))
for i in range (1,11,1):
    print(f"({i}*{numero} = {i*numero}")

