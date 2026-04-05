
import random



participantes =  input("Ingrese los participantes: (separados por coma)").split(",")
participantes = [p.strip().lower() for p in participantes ]




if len(participantes) < 3: 
    print("ERROR.Debe haber al menos 3 participantes")
elif len(participantes) != len(set(participantes)): 
    print("ERROR.Hay participantes repetidos")
else:
    while True: 
        amigo_invisible = participantes.copy()
        random.shuffle(amigo_invisible)
        sigo = True
        for p,a in zip(participantes,amigo_invisible):
            if p == a: 
                sigo = False
                break
        if sigo:
            break
    for p,a in zip(participantes,amigo_invisible):
        print(f"{p}---->{a}")

        



     


