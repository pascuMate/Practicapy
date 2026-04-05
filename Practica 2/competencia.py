rounds = rounds = [
{
    'theme': 'Entrada',
    'scores': {
        'Valentina': {'judge_1': 8, 'judge_2': 7, 'judge_3': 9},
        'Mateo': {'judge_1': 7, 'judge_2': 8, 'judge_3': 7},
        'Camila': {'judge_1': 9, 'judge_2': 9, 'judge_3': 8},
        'Santiago': {'judge_1': 6, 'judge_2': 7, 'judge_3': 6},
        'Lucía': {'judge_1': 8, 'judge_2': 8, 'judge_3': 8},
    }
},
{
    'theme': 'Plato principal',
    'scores': {
        'Valentina': {'judge_1': 9, 'judge_2': 9, 'judge_3': 8},
        'Mateo': {'judge_1': 8, 'judge_2': 7, 'judge_3': 9},
        'Camila': {'judge_1': 7, 'judge_2': 6, 'judge_3': 7},
        'Santiago': {'judge_1': 9, 'judge_2': 8, 'judge_3': 8},
        'Lucía': {'judge_1': 7, 'judge_2': 8, 'judge_3': 7},
    }
},
{
    'theme': 'Postre',
    'scores': {
        'Valentina': {'judge_1': 7, 'judge_2': 8, 'judge_3': 7},
        'Mateo': {'judge_1': 9, 'judge_2': 9, 'judge_3': 8},
        'Camila': {'judge_1': 8, 'judge_2': 7, 'judge_3': 9},
        'Santiago': {'judge_1': 7, 'judge_2': 7, 'judge_3': 6},
        'Lucía': {'judge_1': 9, 'judge_2': 9, 'judge_3': 9},
    }
},
{
    'theme': 'Cocina internacional',
    'scores': {
        'Valentina': {'judge_1': 8, 'judge_2': 9, 'judge_3': 9},
        'Mateo': {'judge_1': 7, 'judge_2': 6, 'judge_3': 7},
        'Camila': {'judge_1': 9, 'judge_2': 8, 'judge_3': 8},
        'Santiago': {'judge_1': 8, 'judge_2': 9, 'judge_3': 7},
        'Lucía': {'judge_1': 7, 'judge_2': 7, 'judge_3': 7},
    }
},
{
    'theme': 'Final libre',
    'scores': {
        'Valentina': {'judge_1': 9, 'judge_2': 8, 'judge_3': 9},
        'Mateo': {'judge_1': 8, 'judge_2': 9, 'judge_3': 7},
        'Camila': {'judge_1': 7, 'judge_2': 7, 'judge_3': 7},
        'Santiago': {'judge_1': 9, 'judge_2': 9, 'judge_3': 9},
        'Lucía': {'judge_1': 8, 'judge_2': 8, 'judge_3': 8},
    }
}
]

num_ronda = 1


tablaPosiciones = {}
rondas_ganadas = {}
mejor_ronda = {}


for ronda in rounds: 
    scores = ronda["scores"]

    max_puntos = -1 
    participante_ganador = None

    for participante in scores:
        jueces = scores[participante]
        puntajeParticipante = 0

        for juez in jueces: 
            puntajeParticipante += jueces[juez]

        print(ronda["theme"], participante, puntajeParticipante)


        if participante not in tablaPosiciones: 
            rondas_ganadas[participante] = 0
            tablaPosiciones[participante] = puntajeParticipante
            mejor_ronda[participante] = puntajeParticipante

        else:


            tablaPosiciones[participante] +=puntajeParticipante
    
            if mejor_ronda[participante] < puntajeParticipante:
                mejor_ronda[participante] = puntajeParticipante
        


        if puntajeParticipante > max_puntos: 
            max_puntos = puntajeParticipante
            participante_ganador = participante

    rondas_ganadas[participante_ganador] +=1


    print(f"Ganador de la ronda: {num_ronda} es: {participante_ganador} con una cantidad de {max_puntos}")

    ranking = sorted(tablaPosiciones.items(),key=lambda x:x[1],reverse=True) 

    for jugador,puntos in ranking:
        print("",jugador,puntos)

    num_ronda += 1 

cantidad_rondas = len(rounds)

ranking = sorted(tablaPosiciones.items(),key=lambda x:x[1],reverse=True)
for participante,puntos in ranking: 
    promedio = puntos/cantidad_rondas

    print(participante,
          "Total: " ,puntos,
          "Rondas Ganadas: ",rondas_ganadas[participante],
          "Mejor Ronda: ",mejor_ronda[participante],
          "Promedio:",promedio  
          )

