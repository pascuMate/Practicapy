students = [
{"name": "  Ana García ", "grade": "8", "status":
"aprobado"},
{"name": "pedro lópez", "grade": "4", "status":
"DESAPROBADO"},
{"name": "MARÍA FERNÁNDEZ", "grade": "10", "status":
"Aprobado"},
{"name": "ana garcía", "grade": "9", "status":
"aprobado"},
{"name": None, "grade": "7", "status": "aprobado"},
{"name": "Luis Martínez  ", "grade": None, "status":
"aprobado"},
{"name": " carlos RUIZ", "grade": "6", "status":
"aprobado"},
{"name": "PEDRO LÓPEZ ", "grade": "3", "status":
"desaprobado"},
{"name": "  ", "grade": "5", "status": "aprobado"},
{"name": "María Fernández", "grade": "7", "status":
"APROBADO"},
{"name": "Sofía Torres", "grade": "9", "status":
"Aprobado"},
{"name": "  sofía torres ", "grade": "8", "status":
"aprobado"},
{"name": "Carlos Ruiz", "grade": "6", "status":
"APROBADO"},
{"name": "Roberto Díaz", "grade": "absent", "status":
"ausente"},
{"name": "roberto díaz", "grade": "", "status":
"Ausente"},
{"name": None, "grade": None, "status": None},
{"name": "Laura Méndez", "grade": "7", "status":
"aprobado"},
{"name": "  laura méndez", "grade": "8", "status":
"Aprobado"},
{"name": "GABRIELA RÍOS", "grade": "5", "status":
"aprobado"},
{"name": "gabriela ríos ", "grade": "4", "status":
"Desaprobado"},
]

registros_limpios = []

for s in students: 
    if s["name"] is None or s["name"].strip() == "":
        continue
    if s["grade"] is None or s["grade"].strip() ==  "":
        continue
    elif not s["grade"].strip().isDigit(): 
        continue
    else:
        registros_limpios.append(s)


estudiantes = {}


for s in registros_limpios: 
    nombre = s["name"] #variables que me llevan el esstudiante actual 
    estado = s["status"]
    nota =  s["grade"]

    if nombre not in estudiantes: 
        estudiantes[nombre] = {
            "nota" : nota,
            "estado" : estado
        }
    else: 
        if nota > estudiantes[nombre]["nota"]:
            estudiantes[nombre]["nota"] = nota
            estudiantes[nombre]["estado"] = estado
