mail = input("Ingrese un mail: ")

if mail.count("@") != 1: 
    print("Mail invalido.")
else: 
    primera,segunda = mail.split("@")


    if len(primera) == 0:
        print("Mail invalido")
    elif segunda.count(".") == 0: 
        print("Mail invalido.")
    elif primera.startswith("@") or segunda.endswith("."):
        print("Mail invalido.")
    
    else: 
        dominio = segunda.split(".")
        if len(dominio[-1]) < 2: 
            print("Mail invalido.")
        else: 
            print("Mail valido.")
