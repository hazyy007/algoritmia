import random
from typing import List, Tuple, Optional, Dict

#greedy_change con stock limitado
def greedy_change_mod(coins : dict[int, int], amount:int) ->tuple[list[int],int]:
    solu=[]
    coins_sorted = dict(sorted(coins.items(), reverse=True))
    for moneda, stock in coins_sorted.items():
        while amount >= moneda and stock > 0:
            amount=amount- moneda
            solu.append(moneda) 
            stock -= 1
    return solu,amount
def greedy_change(coins : list[int], amount:int) ->tuple[list[int],int]:
    solu=[]
    coins = sorted(coins, reverse=True)
    for i in range(len(coins)):
        while amount >= coins[i]:
            amount=amount-coins[i]
            solu.append(coins[i])
    return solu,amount


#Parámetro minimize: bool = True y Formato de salida como diccionario
def optimal_change(coins: list[int], amount: int, minimize: bool = True) -> dict[int, int] | None:
    if amount == 0:
        return {}
    coins = sorted(coins, reverse=True)
    dp = [None] * (amount + 1)
    dp[0] = 0                                  

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i-coin] is not None:
                if minimize:
                    if dp[i] is None or dp[i-coin] + 1 < dp[i]:
                        dp[i] = dp[i-coin] + 1
                else:
                    if dp[i] is None or dp[i-coin] + 1 > dp[i]:
                        dp[i] = dp[i-coin] + 1

    if dp[amount] is None:
        return None
    solu = {}
    i = amount
    while i > 0:
        for coin in coins:
            if i >= coin and dp[i - coin] is not None and dp[i - coin] == dp[i] - 1:
                if coin not in solu:
                    solu[coin] = 0
                solu[coin] += 1
                i = i - coin
                break

    return solu



#compare_change Rango configurable, Recuentos y peor desvío, Simplificar la tabla dp
def compare_change(coins: list[int], max_amount: int, min_amount: int = 1) -> dict[str, int]:
    result: dict[str, int] = {
        "optimal": 0,
        "suboptimal": 0,
        "greedy_failed": 0,
        "impossible": 0,
        "max_extra_coins": 0
    }
    
    if max_amount < 1 or max_amount < min_amount or min_amount < 1:
        return result

    coins = sorted(coins, reverse=True)
    dp = [None] * (max_amount + 1)
    dp[0] = 0
    
    for i in range(1, max_amount + 1):
        for coin in coins:
            if i >= coin and dp[i-coin] is not None:
                if dp[i] is None or dp[i-coin] + 1 < dp[i]:
                    dp[i] = dp[i-coin] + 1

    for a in range(min_amount, max_amount + 1):
        g_selected, g_rem = greedy_change(coins, a)
        
        if dp[a] is None:
            result["impossible"] += 1
        elif g_rem != 0:
            result["greedy_failed"] += 1
        elif len(g_selected) == dp[a]:
            result["optimal"] += 1
        else:   
            result["suboptimal"] += 1
            extra = len(g_selected) - dp[a]
            if result["max_extra_coins"] < extra:
                result["max_extra_coins"] = extra
            
    return result

result = compare_change([4, 3, 1], 3, min_amount=5)
print (result)


#activity selection: Tiempo de descanso y Tiempo total ocupado
def activity_selection(activities: list[tuple[str, int, int]], gap: int = 0) -> tuple[list[tuple[str, int, int]], int]:
    sorted_activities = sorted(activities, key=lambda x: (x[2], x[1], x[0]))
    selected_activities = []
    total_time = 0
    last_ended_time = None

    for activity in sorted_activities:
        start_time = activity[1]

        if last_ended_time is None or start_time >= last_ended_time + gap:
            selected_activities.append(activity)
            last_ended_time = activity[2]
            total_time += (last_ended_time - start_time)

    return selected_activities, total_time




def job_scheduling(jobs: list[tuple[str, int, int]], max_slots: int | None = None) -> tuple[list[tuple[str, int, int] | None], int, list[tuple[str, int, int]]]:
    if not jobs:
        return [], 0, []
    if max_slots is not None:
        max_deadline = min((max(job[2] for job in jobs)), max_slots)
    else:
        max_deadline = max(job[2] for job in jobs)
    
    sorted_jobs = sorted(jobs, key=lambda x: (-x[1], x[2], x[0]))
    schedule = [None] * max_deadline
    total_profit = 0
    discarded = []

    
    for job in sorted_jobs:
        profit = job[1]
        deadline = job[2]
        placed = False
        for i in range(min(deadline, max_deadline) - 1, -1, -1):
            if schedule[i] is None:
                schedule[i] = job
                total_profit += profit
                placed = True
                break
        if not placed:
            discarded.append(job)
            
    return schedule, total_profit, discarded

jobs = [("A", 100, 2), ("B", 19, 1), ("C", 27, 2), ("D", 25, 1), ("E", 15, 3)]
solucion = job_scheduling(jobs, max_slots=0)

print(solucion)