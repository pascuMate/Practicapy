#Escribe un programa que solicite al usuario una cantidad de segundos 

segundos = int(input("Ingrese cantidad de segundos: "))

#escriba cuantas horas representa 
horas = segundos//3600
minutos = (segundos % 3600) // 60 # el % te da el resto de una operacion, y // parte entera 
segundos = segundos % 60 

print(f"La cantidad de segundos ingresada representa {horas}horas:{minutos}min:{segundos}seg ")
