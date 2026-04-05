#Crea un programa que dado un número N ingresado por el usuario, imprima los
#números del 1 al N pero saltee los múltiplos de 5. Nota: utilizá la sentencia continue

number  = int(input("Ingrese un numero: "))
i = 1 
for i in range (1,(number+1),1):
    if i % 5 == 0 :   # % ---------> resto de operacion 
        continue

    print(i)
