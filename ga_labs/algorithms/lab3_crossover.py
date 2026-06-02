import random

def crossover_1punto(p1, p2):
    pt = random.randint(1, len(p1) - 1)
    h1 = p1[:pt] + p2[pt:]
    h2 = p2[:pt] + p1[pt:]
    return h1, h2, pt

def crossover_2puntos(p1, p2):
    n = len(p1)
    pt1 = random.randint(1, n - 2)
    pt2 = random.randint(pt1 + 1, n - 1)
    h1 = p1[:pt1] + p2[pt1:pt2] + p1[pt2:]
    h2 = p2[:pt1] + p1[pt1:pt2] + p2[pt2:]
    return h1, h2, pt1, pt2

def crossover_uniforme(p1, p2, prob=0.5):
    h1, h2, mask = [], [], []
    for g1, g2 in zip(p1, p2):
        if random.random() < prob:
            h1.append(g2); h2.append(g1); mask.append(1)
        else:
            h1.append(g1); h2.append(g2); mask.append(0)
    return h1, h2, mask

def run_lab3_logic(n_genes):
    p1 = [random.randint(0, 1) for _ in range(n_genes)]
    p2 = [random.randint(0, 1) for _ in range(n_genes)]
    
    h1_1p, h2_1p, pt1 = crossover_1punto(p1, p2)
    h1_2p, h2_2p, pt2a, pt2b = crossover_2puntos(p1, p2)
    h1_u, h2_u, mask = crossover_uniforme(p1, p2)
    
    return {
        'p1': p1, 'p2': p2,
        'one_point': {'h1': h1_1p, 'h2': h2_1p, 'pt': pt1},
        'two_point': {'h1': h1_2p, 'h2': h2_2p, 'pt1': pt2a, 'pt2': pt2b},
        'uniform': {'h1': h1_u, 'h2': h2_u, 'mask': mask}
    }
