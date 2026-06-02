import random
import math

# --- DATOS PARA MOCHILA ---
OBJETOS_MOCHILA = [
    {"nombre": "Laptop", "valor": 500, "peso": 3},
    {"nombre": "Cámara", "valor": 300, "peso": 1},
    {"nombre": "Libro", "valor": 50, "peso": 2},
    {"nombre": "Comida", "valor": 150, "peso": 4},
    {"nombre": "Botiquín", "valor": 200, "peso": 1},
    {"nombre": "Manta", "valor": 100, "peso": 3},
    {"nombre": "Reloj", "valor": 400, "peso": 1},
    {"nombre": "Linterna", "valor": 80, "peso": 2}
]
PESO_MAX_MOCHILA = 10

# --- FUNCIONES DE FITNESS ---

def fitness_x2(cromosoma):
    # Cromosoma es lista de bits [1,0,1...]
    x = int("".join(map(str, cromosoma)), 2)
    return x ** 2

def fitness_mochila(cromosoma):
    valor = 0; peso = 0
    for i, bit in enumerate(cromosoma):
        if bit == 1:
            valor += OBJETOS_MOCHILA[i]["valor"]
            peso += OBJETOS_MOCHILA[i]["peso"]
    if peso > PESO_MAX_MOCHILA: return 0, peso
    return valor, peso

# --- LOGICA PRINCIPAL GA ---

def run_lab5_logic(n_ind, n_gen, prob_mut_pct, problem_type='x2'):
    prob_mut = prob_mut_pct / 100
    prob_cross = 0.8
    k_torneo = 3
    hist_max = []; hist_avg = []
    log_steps = []
    
    # 1. Inicialización
    if problem_type == 'mochila':
        n_genes = len(OBJETOS_MOCHILA)
    else:
        n_genes = 5 # Para x^2
        
    pop = [[random.randint(0, 1) for _ in range(n_genes)] for _ in range(n_ind)]

    # 2. Ciclo Evolutivo
    for gen in range(n_gen):
        if problem_type == 'mochila':
            results = [fitness_mochila(ind) for ind in pop]
            fits = [r[0] for r in results]
        else:
            fits = [fitness_x2(ind) for ind in pop]
            results = [(f, 0) for f in fits] # Peso no aplica
            
        f_best = max(fits)
        f_avg = sum(fits)/len(fits)
        best_idx = fits.index(f_best)
        best_ind = pop[best_idx]
        best_peso = results[best_idx][1]
        
        hist_max.append(f_best)
        hist_avg.append(f_avg)
        
        # Log para el frontend
        if gen < 5 or gen == n_gen - 1:
            log_steps.append({
                'gen': gen + 1,
                'best': float(f_best),
                'avg': float(round(f_avg, 1)),
                'peso': best_peso
            })
        
        # Siguiente Generación
        nueva_pop = []
        while len(nueva_pop) < n_ind:
            def select():
                c = random.sample(list(zip(pop, fits)), k_torneo)
                return max(c, key=lambda x: x[1])[0][:]
            
            pa1 = select(); pa2 = select()
            
            if random.random() < prob_cross:
                pt = random.randint(1, n_genes-1)
                h1 = pa1[:pt] + pa2[pt:]
                h2 = pa2[:pt] + pa1[pt:]
            else:
                h1, h2 = pa1[:], pa2[:]
            
            for h in [h1, h2]:
                for i in range(len(h)):
                    if random.random() < prob_mut:
                        h[i] = 1 - h[i]
                if len(nueva_pop) < n_ind:
                    nueva_pop.append(h)
        pop = nueva_pop

    # 3. Datos Extra
    extra_data = {}
    if problem_type == 'mochila':
        extra_data['objetos'] = [OBJETOS_MOCHILA[i]["nombre"] for i, b in enumerate(best_ind) if b == 1]
        extra_data['peso'] = best_peso
        
    return {
        'labels': [i for i in range(n_gen)],
        'fitness_max': hist_max,
        'fitness_prom': hist_avg,
        'log_steps': log_steps,
        'mejor_final': {
            'x': int("".join(map(str, best_ind)), 2) if problem_type == 'x2' else 0,
            'fit': float(f_best),
            'peso': best_peso
        },
        'ultima_poblacion': ["".join(map(str, ind)) for ind in pop[:5]],
        'problem_type': problem_type,
        'extra': extra_data
    }
