import time
import numpy as np

def time_measure(f, dataprep, Nlist, Nrep = 1000, Nstat = 100):
    result = []
    for n in Nlist:
        times = []
        for _ in range(Nstat):
            data = dataprep(n)
            t0 = time.perf_counter()
            for _ in range(Nrep):
                f(data)
            t1 = time.perf_counter()
            times.append((t1 - t0) / Nrep)
        mean = float(np.mean(times))
        var = float(np.var(times))
        result.append((mean, var))

    return result

def find_duplicates(lst) -> list:
    if not lst:
        return []
    visitado = set()
    añadido = set()
    repetidos = []
    for x in lst:
        if x in visitado:
            if x not in añadido:
                repetidos.append(x)
                añadido.add(x)
        else:
            visitado.add(x)
    return repetidos


def has_sum_pair(lst, target) -> bool:
    if not lst:
        return False
    visitado = set()
    for x in lst:
        if (target - x) in visitado:
            return True
        else:
            visitado.add(x)
    return False

def rle_encode_naive(lst) -> list:
    if not lst:
        return []
    res = []
    current = lst[0]
    count = 0
    for i in lst:
        if current == i:
            count += 1
        else:
            res = res + [(current,   count)]
            current = i
            count = 1
    res = res + [(current + count)]
    return res

def rle_encode_optimized(lst) -> list:
    if not lst:
        return []
    res = []
    current = lst[0]
    count = 0
    for i in lst:
        if current == i:
            count += 1
        else:
            res.append((current, count))
            current = i
            count = 1
    res.append((current, count))
    return res

def init_cd(n: int)-> np.ndarray:
    return np.full(n, -1, dtype=int)

def union(rep_1: int, rep_2: int, p_cd: np.ndarray)-> int:
    if rep_1 == rep_2:
        return int(rep_1)

    if p_cd[rep_1] < p_cd[rep_2]:
        p_cd[rep_2] = rep_1
        return int(rep_1)
    elif p_cd[rep_1] > p_cd[rep_2]:
        p_cd[rep_1] = rep_2
        return int(rep_2)
    else:
        p_cd[rep_2] = rep_1
        p_cd[rep_1] -= 1
        return int(rep_1)

def find(ind: int, p_cd: np.ndarray)-> int:
    root = ind
    while p_cd[root] >= 0:
        root = int((p_cd[root]))
    curr = ind
    while curr != root:
        nxt = int(p_cd[curr])
        p_cd[curr] = root
        curr = nxt
    return int(root)

def cd_2_dict(p_cd: np.ndarray) -> dict:
    d = {}
    for i in range(len(p_cd)):
        rep = find(i, p_cd)
        if rep not in d:
            d[rep] = []
        d[rep].append(i)
    return d

def ccs(n: int, l: list) -> dict:
    p_cd = init_cd(n)
    for u, v in l:
        rep_u = find(u, p_cd)
        rep_v = find(v, p_cd)
        if rep_u != rep_v:
            union(rep_u, rep_v, p_cd)
    return cd_2_dict(p_cd)
