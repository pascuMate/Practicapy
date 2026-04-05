#ANALISIS DE HASHTAG
#Dadas las siguientes publicaciones de una red social, extraiga todos los
#hashtags (palabras que comienzan con #), cuente la frecuencia de cada uno, y
#muestre los hashtags trending (los que aparecen más de una vez).

posts = [
"Arrancando el lunes con energía #Motivación #NuevaSemana","Terminé mi primer proyecto en Python #Python #Programación #OrgullosoDeMi","No puedo creer el final de la serie #SinSpoilers #SerieAdicta",
"Nuevo video en el canal sobre #InteligenciaArtificial y #Python",
"Entrenamiento de hoy completado #Fitness #Motivación #NoPainNoGain",
"Leyendo sobre #InteligenciaArtificial y el futuro del trabajo #Tecnología",
"Arranqué a estudiar #Programación por mi cuenta #Python #Autodidacta",
"Finde de lluvia, maratón de series #SerieAdicta #Relax",
"Workshop de #InteligenciaArtificial en la universidad #Tecnología #Programación"
]

hashtag = []


for p in posts: 
    palabras = p.split()
    for palabra in palabras:
        if palabra.startswith("#"):
            hashtag.append(palabra)


repetidos = {}
## creo un diccionario para contar las apariciones 

for h in hashtag: 
    if h in repetidos: 
        repetidos[h] += 1 
    else:
        repetidos[h] = 1 
print(repetidos)

unicos =  list(set(hashtag)) #uso un set para quedarme con los unicos 

print("Hashtag trending, mas de una aparicion: ")

for v in repetidos.items():
    if v[1] > 1: 
        print(v)

    


print("La cantidad de hashtag unicos es de: ",len(unicos))