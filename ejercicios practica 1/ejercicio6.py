
# Modifica el ejercicio 4 para que, en lugar de imprimir los números, genere dos listas:
#una con los múltiplos de 5 y otra con el resto de los números. Imprimí ambas listas al
#finalizar.



number  = int(input("Ingrese un numero: "))
i = 1 
multiplos = []
otralista = [] 
for i in range(1,number+1): 
    if i % 5 == 0: 
        multiplos.append(i)
    else:
        otralista.append(i)
print(multiplos)
print(otralista)


#### con list comprehension 

multiplos = [i for i in range (1,number+1) if i%5 == 0]
otros =  [i for i in range (1,number + 1)  if i%5 != 0 ]

print(otros)
print(multiplos)