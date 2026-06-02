import random

def seleccion_ruleta(poblacion, fitness_vals):
    """
    Selección por Ruleta idéntica al ejemplo HTML.
    """
    total = sum(fitness_vals)
    if total == 0:
        return random.choice(poblacion), 0
    
    pick = random.uniform(0, total)
    acumulado = 0
    for i, (ind, f) in enumerate(zip(poblacion, fitness_vals)):
        acumulado += f
        if acumulado >= pick:
            return ind, i
    return poblacion[-1], len(poblacion) - 1

def run_lab1_logic(n_ind, n_genes):
    """Genera datos tal cual el simulador JS del HTML."""
    pop = [[random.randint(0, 1) for _ in range(n_genes)] for _ in range(n_ind)]
    fits = [sum(ind) for ind in pop]
    total = sum(fits)
    
    # 5 selecciones como en el JS
    selecciones = []
    for _ in range(5):
        sel, idx = seleccion_ruleta(pop, fits)
        selecciones.append({
            'dna': "".join(map(str, sel)),
            'fitness': sum(sel),
            'id': idx + 1
        })
        
    return {
        'poblacion': ["".join(map(str, ind)) for ind in pop],
        'fitness_vals': fits,
        'total': total,
        'selecciones': selecciones,
        'labels': [f"Ind {i+1}" for i in range(n_ind)],
        'data': [round((f/total)*100, 1) if total > 0 else 0 for f in fits]
    }
