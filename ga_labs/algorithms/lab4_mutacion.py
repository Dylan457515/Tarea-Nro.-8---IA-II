import random

def mutacion_binaria(individuo, prob_mut=0.05):
    mutado = individuo[:]
    posiciones = []
    for i in range(len(mutado)):
        if random.random() < prob_mut:
            mutado[i] = 1 - mutado[i]
            posiciones.append(i)
    return mutado, posiciones

def run_lab4_logic(n_genes, prob_mut_pct):
    prob = prob_mut_pct / 100
    ind = [random.randint(0, 1) for _ in range(n_genes)]
    mutated, pos = mutacion_binaria(ind, prob)
    
    return {
        'original': ind,
        'mutado': mutated,
        'posiciones': pos,
        'prob': prob,
        'num_mutaciones': len(pos)
    }
