import time
import numpy as np

def time_measure(f, dataprep, Nlist, Nrep = 1000, Nstat = 100):
    result = []
    total_t = 0.0
    for n in Nlist:
        times = []
        for _ in range(Nstat):
            data = dataprep(n)
            for _ in range(Nrep):
                copia_data = data.copy()
                t0 = time.perf_counter()
                f(copia_data)
                t1 = time.perf_counter()
                total_t += (t1-t0)
            times.append(total_t / Nrep)
        mean = float(np.mean(times))
        std = float(np.std(times))
        min_t = float(min(times))
        result.append((mean, std, min_t))

    return result


def find_duplicates(lst, k = 2) -> list:
    if not lst:
        return []
    res = []
    count = {}

    for x in lst:
        if x in count:
            count[x] += 1

        else:
            count[x] = 1

    for x in count:
        if count[x] >= k:
            res.append(x)

    return res

def has_sum_pair(lst, target) -> tuple:
    visitado = {}
    for i in range(len(lst)):
        if (target - lst[i]) in visitado:
            return (visitado[target - lst[i]], i)
        else:
            visitado[lst[i]] = i

    return None

def rle_encode_optimized(lst, min_len = 1) -> list:
    if not lst:
        return []
    res = []
    current = lst[0]
    count = 0
    for i in lst:
        if current == i:
            count += 1
        else:
            if count >= min_len:
                res.append((current, count))
            current = i
            count = 1
    if count >= min_len:
        res.append((current, count))
    return res

def union(rep_1: int, rep_2: int, p_cd: np.ndarray) -> int:
    if rep_1 == rep_2:
        return int(rep_1)
    elif p_cd[rep_1] <= p_cd[rep_2]:
        p_cd[rep_1] += p_cd[rep_2]
        p_cd[rep_2] = rep_1
        return int(rep_1)
    else:
        p_cd[rep_2] += p_cd[rep_1]
        p_cd[rep_1] = rep_2
        return int(rep_2)

def find(ind: int, p_cd: np.ndarray, compress: bool = True) -> tuple:
    if compress == True:
        root = ind
        steps = 0
        while p_cd[root] >= 0:
            root = int((p_cd[root]))
        curr = ind
        while curr != root:
            nxt = int(p_cd[curr])
            p_cd[curr] = root
            curr = nxt
            steps += 1
        return (int(root), int(steps))
    else:
        root = ind
        steps = 0
        while p_cd[root] >= 0:
            root = int((p_cd[root]))
        curr = ind
        while curr != root:
            nxt = int(p_cd[curr])
            curr = nxt
            steps += 1
        return (int(root), int(steps))

def cd_2_dict(p_cd: np.ndarray, min_size: int = 1) -> dict:
    d = {}
    res = {}
    for i in range(len(p_cd)):
        rep = find(i, p_cd)
        if rep not in d:
            d[rep] = []
        d[rep].append(i)
    for k in d:
        if len(d[k]) >= min_size:
            res[k] = d[k]

    return res