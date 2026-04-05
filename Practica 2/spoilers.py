

spoilers = input("Ingrese palabras que consideras spoiler:(separadas con coma) ")

review = """La película sigue a un grupo de astronautas que 
viajan a Marte
en una misión de rescate. El capitán Torres lidera al equipo 
a través
de tormentas solares y fallos en el sistema de navegación. Al 
llegar
a Marte descubren que la base está abandonada y los 
suministros
destruidos. Torres decide sacrificar la nave nodriza para 
salvar
al equipo y logran volver a la Tierra en una cápsula de 
emergencia.
El final revela que Torres sobrevivió gracias a un pasaje 
secreto."""

lista_palabras = spoilers.split(",")
review = review.lower()
review_nueva = []

for palabra in lista_palabras: 
    palabra = palabra.lower()
    review = review.replace(palabra,"*" * len(palabra))

print(review)   
