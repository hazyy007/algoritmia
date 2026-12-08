import math, random 
def needleman_wunsch_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:
    """
    Construye y devuelve la matriz completa de programación dinámica para el 
    alineamiento global de dos secuencias mediante el algoritmo Needleman-Wunsch.

    La matriz resultante tiene dimensiones (len(seq2) + 1) x (len(seq1) + 1), 
    donde seq1 se desarrolla a lo largo de las columnas y seq2 a lo largo de las filas.

    :param seq1: Primera secuencia a alinear (desarrollada en columnas).
    :param seq2: Segunda secuencia a alinear (desarrollada en filas).
    :param match: Puntuación acordada para una coincidencia de caracteres.
    :param mismatch: Penalización por diferencia de caracteres.
    :param gap: Penalización por introducción de hueco (gap).
    :return: Matriz de programación dinámica (lista de listas de enteros).
    """
    columnas = len(seq1) + 1
    filas = len(seq2) + 1
    matriz = [[0 for _ in range(columnas)] for _ in range(filas)]

    for i in range(filas):
        matriz[i][0] = i * gap

    for j in range(columnas):
        matriz[0][j] = j * gap


    for i in range(1, filas):
        for j in range(1, columnas):

            if seq2[i-1] == seq1[j-1]:
                score = match
            else:
                score = mismatch

            diagonal = matriz[i-1][j-1] + score

            arriba = matriz[i-1][j] + gap
            izquierda = matriz[i][j-1] + gap

            matriz[i][j] = max(diagonal, arriba, izquierda)
    return matriz

def needleman_wunsch_backtracking_mod(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1, prefer_gap: bool = False) -> tuple[str, str, int, dict[str, int]]:
    """"
    Reconstruye las secuencias alineadas globalmente y calcula el score total a partir 
    de la matriz de programación dinámica de Needleman-Wunsch mediante backtracking.

    El backtracking comienza en la esquina inferior derecha (len(seq2), len(seq1)) y 
    recorre la matriz hasta la esquina superior izquierda (0, 0). 
    En la estructura de la matriz, seq1 se desarrolla en columnas y seq2 en filas.

    :param matrix: Matriz de programación dinámica previamente calculada.
    :param seq1: Primera secuencia original (desarrollada en columnas).
    :param seq2: Segunda secuencia original (desarrollada en filas).
    :param match: Puntuación acordada para una coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Tupla con (aligned_seq1, aligned_seq2, total_score).
    """
    i = len(seq2)
    j = len(seq1)
    align1 = ""
    align2 = ""
    dic = {
        "match" : 0,
        "mismatch" : 0,
        "gap" : 0
    }

    while i > 0 or j > 0:
        if i > 0 and j > 0:
            if seq2[i-1] == seq1[j-1]:
                score = match
            else:
                score = mismatch
        else:
            score = 0
        if prefer_gap:
            #arriba
            if i > 0 and  matrix[i][j] == matrix[i-1][j] + gap:
                align1 += "-"
                align2 += seq2[i-1]
                i -= 1
                dic["gap"] += 1
            #izquierda
            elif j > 0 and matrix[i][j] == matrix[i][j-1] + gap:
                align1 += seq1[j-1]
                align2 += "-"
                j -= 1
                dic["gap"] += 1
            #diagonal
            elif i > 0 and j > 0 and matrix[i][j] == matrix[i-1][j-1] + score:
                align1 += seq1[j-1]
                align2 += seq2[i-1]
                if seq2[i-1] == seq1[j-1]:
                    dic["match"] += 1
                else:
                    dic["mismatch"] += 1
                i -= 1
                j -= 1
        else:
            #diagonal
            if i > 0 and j > 0 and matrix[i][j] == matrix[i-1][j-1] + score:
                align1 += seq1[j-1]
                align2 += seq2[i-1]
                if seq2[i-1] == seq1[j-1]:
                    dic["match"] += 1
                else:
                    dic["mismatch"] += 1
                i -= 1
                j -= 1
            #arriba
            elif i > 0 and  matrix[i][j] == matrix[i-1][j] + gap:
                align1 += "-"
                align2 += seq2[i-1]
                i -= 1
                dic["gap"] += 1
            #izquierda
            elif j > 0 and matrix[i][j] == matrix[i][j-1] + gap:
                align1 += seq1[j-1]
                align2 += "-"
                j -= 1
                dic["gap"] += 1
    align1 = align1[::-1]
    align2 = align2[::-1]
    total_score = matrix[-1][-1]
    return (align1, align2, total_score, dic)

#probar:
#seq1 = "ACT"
#seq2 = "AT"
#m = needleman_wunsch_matrix(seq1, seq2)
#solu = needleman_wunsch_backtracking_mod(m, seq1, seq2)
#print(solu)

def min_path_dp_mod(grid: list[list[int]], allow_diagonal: bool = False) -> tuple[int | None, list[list[int | float]]]:
    n = len(grid)
    m = len(grid[0])
    costes = [[0] * m for _ in range(n)]
    if grid[0][0] == -1:
        costes[0][0] = float('inf')
    else:
        costes[0][0] = grid[0][0]

    #rellenamos la primera fila i = 0
    for j in range(1, m):
        if grid[0][j] == -1:
            costes[0][j] = float('inf')
        else:
            costes[0][j] = costes[0][j-1] + grid[0][j]

    #rellenamos primera columna j = 0
    for i in range(1, n):
        if grid[i][0] == -1:
            costes[i][0] = float('inf')
        else:
            costes[i][0] = costes[i-1][0] + grid[i][0]

    #Rellenamos interior de la tabla
    for i in range(1, n):
        for j in range(1, m):
            if grid[i][j] == -1:
                costes[i][j] = float('inf')
            else:
                if allow_diagonal:
                    costes[i][j] = grid[i][j] + min(costes[i-1][j], costes[i][j-1], costes[i-1][j-1])
                else:
                    costes[i][j] = grid[i][j] + min(costes[i-1][j], costes[i][j-1])

    if costes[n-1][m-1] == float('inf'):
        return (None, costes)
    else:
        return (costes[n-1][m -1], costes)

#grid2 = [
#    [ 1, -1, 2],
#    [-1,  5, 1],
#    [ 3,  1, 1]
#]
#res = min_path_dp_mod(grid2, allow_diagonal=True)
#print(res)




def get_optimal_path(grid: list[list[int]], allow_diagonal: bool = False) -> tuple[int | None, list[tuple[int, int]], list[str]]:
    n = len(grid)
    m = len(grid[0])
    costes_min, coste = min_path_dp_mod(grid, allow_diagonal)
    if costes_min is None:
        return costes_min, [], []

    path = []
    camino = []
    i, j = n - 1, m - 1
    while i > 0 or j > 0:
        path.append((i, j))
        if i == 0:
            j -= 1
            camino.append("D")
        elif j == 0:
            i -= 1
            camino.append("A")
        if allow_diagonal:
            if coste[i-1][j-1] <= coste[i-1][j] and coste[i-1][j-1] <= coste[i][j-1]:
                j -= 1
                i -= 1
                camino.append("DG")
            elif coste[i-1][j] < coste[i][j-1]:
                i -= 1
                camino.append("A")
                
            else:
                j -= 1
                camino.append("D")
        else:
            if coste[i-1][j] < coste[i][j-1]:
                i -= 1
                camino.append("A")
            else:
                j -= 1
                camino.append("D")

    path.append((0, 0))
    path.reverse()
    camino.reverse()
    return costes_min, path, camino

#grid2 = [
#    [ 1, -1, 2],
#    [-1,  5, 1],
#    [ 3,  1, 1]
#]
#res = get_optimal_path(grid2, allow_diagonal=True)
#print(res)


def simulate_particle_with_barrier_mod(steps: int, max_radius: float, step_size: float = 1.0,) -> tuple[bool, int]:
    x, y = 0.0, 0.0
    paso = 0
    if steps <= 0:
        return False, paso
    for i in range(steps):
        theta = random.uniform(0, 2*math.pi)
        x += step_size * math.cos(theta)
        y += step_size * math.sin(theta)
       
        d = math.sqrt(x**2 + y**2)
        paso += 1
        if d > max_radius:
            return True, paso

    return False, paso

#res = simulate_particle_with_barrier(5, 10.0, step_size=1.0)
#print(res)

def calculate_escape_probability_mod( num_particles: int, num_steps: int, max_radius: float, step_size: float = 1.0,) -> dict[str, float | int | None]:
    stats = {
        "escape_prob" : 0.0,
        "avg_escape_steps" : None,
        "min_escape_steps" : None
    }
    probabilidad = 0.0
    pasos = []
    if num_particles <= 0:
        return stats
    for i in range(num_particles):
        comp, paso = simulate_particle_with_barrier_mod(num_steps, max_radius, step_size)
        if comp == True:
            probabilidad += 1
            pasos.append(paso)
    if len(pasos) > 0:
        stats["escape_prob"] = probabilidad/num_particles
        stats["avg_escape_steps"] = sum(pasos)/len(pasos)
        stats["min_escape_steps"] = min(pasos)
    return stats

res = calculate_escape_probability_mod(1000, 50, 5.0, step_size=1.5)
print(res)
