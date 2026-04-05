#. Escribe un programa que simule una caja registradora: el usuario ingresa precios de
#productos de a uno. Cuando ingresa 0, el programa se detiene y muestra el total
#acumulado. Nota: utilizá la sentencia break cuando haga falta.


recaudacion = 0 

precio = float(input("Ingrese el precio del producto: "))

while precio != 0: 
    recaudacion  = recaudacion + precio 
    precio = float(input("Ingrese el precio del producto: "))
print(f"El total de la caja es de:  ${recaudacion})")


#------> para usar break seria forzar un bucle infinito que lo detiene el break 