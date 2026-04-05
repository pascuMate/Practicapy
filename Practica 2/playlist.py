playlist = [
{"title": "Bohemian Rhapsody", "duration": "5:55"},
{"title": "Hotel California", "duration": "6:30"},
{"title": "Stairway to Heaven", "duration": "8:02"},
{"title": "Imagine", "duration": "3:07"},
{"title": "Smells Like Teen Spirit", "duration": "5:01"},
{"title": "Billie Jean", "duration": "4:54"},
{"title": "Hey Jude", "duration": "7:11"},
{"title": "Like a Rolling Stone", "duration": "6:13"},
]


cancion_corta = ""
cancion_larga = ""


tiempo_min = 9999
tiempo_max = 0
duracion_playlist = 0 

for cancion in playlist: 
    duracion = cancion["duration"]
    minutos,segundos = duracion.split(":")
    total_segundos = int(minutos) * 60 + int(segundos)
    duracion_playlist += total_segundos

    if total_segundos > tiempo_max:
        tiempo_max = total_segundos 
        cancion_larga = cancion["title"]
    if total_segundos < tiempo_min:
        tiempo_min = total_segundos
        cancion_corta = cancion["title"] 

print(f"La duracion total de la playlist fue de: {duracion_playlist//60} min {duracion_playlist%60:02d} ss")
print(f"La cancion mas larga es: {cancion_larga} con una duracion de: {tiempo_max//60} min {tiempo_max%60:02d} ss")
print(f"La cancion mas corta es: {cancion_corta} con una duracion de: {tiempo_max//60} min {tiempo_min%60:02d} ss")