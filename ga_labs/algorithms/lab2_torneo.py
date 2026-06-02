import random

def seleccion_torneo(poblacion, fitness_vals, k=3):
    """
    Selección por Torneo idéntica al ejemplo HTML.
    """
    # contendientes = random.sample con tuplas (ind, fitness, index)
    candidatos = list(zip(poblacion, fitness_vals, range(len(poblacion))))
    contendientes = random.sample(candidatos, min(k, len(candidatos)))
    ganador = max(contendientes, key=lambda x: x[1])
    return ganador

def run_lab2_logic(n_ind, k_torneo):
    """Genera datos para 4 rondas de torneo como en el JS."""
    n_genes = 8
    pop = [[random.randint(0, 1) for _ in range(n_genes)] for _ in range(n_ind)]
    fits = [sum(ind) for ind in pop]
    
    rondas = []
    for _ in range(4):
        winner_tuple = seleccion_torneo(pop, fits, k_torneo)
        
        # Necesitamos saber quiénes compitieron en este torneo específico
        # Simulación de la lógica interna de la función para el log
        candidatos = list(zip(pop, fits, range(len(pop))))
        participantes = random.sample(candidatos, min(k_torneo, len(candidatos)))
        round_winner = max(participantes, key=lambda x: x[1])
        
        rondas.append({
            'participantes_ids': [p[2] + 1 for p in participantes],
            'participantes_fits': [p[1] for p in participantes],
            'ganador_id': round_winner[2] + 1,
            'ganador_dna': "".join(map(str, round_winner[0])),
            'ganador_fit': round_winner[1]
        })
        
    return {
        'poblacion': ["".join(map(str, ind)) for ind in pop],
        'fitness_vals': fits,
        'rondas': rondas,
        'labels': [f"Ind {i+1}" for i in range(n_ind)],
        'data': fits
    }
