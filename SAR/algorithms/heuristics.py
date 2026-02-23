import math
from typing import Any, Tuple
from algorithms import utils
from algorithms.problems import MultiSurvivorProblem


def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0


def manhattanHeuristic(state, problem):
    """
    The Manhattan distance heuristic.
    """
    x, y = state
    gx, gy = problem.goal
    return abs(x - gx) + abs(y - gy)


def euclideanHeuristic(state, problem):
    """
    The Euclidean distance heuristic.
    """
    x, y = state
    gx, gy = problem.goal
    return math.hypot(x - gx, y - gy)

# Intento inicial
def survivorHeuristicInitial(state: Tuple[Tuple, Any], problem: MultiSurvivorProblem):
    """
    En esta version se calcula la distancia Manhattan al sobreviviente mas cercano, por lo cual es admisible pues no sobre estima
    pero expande mas nodos y al no implementar cache puede hacer calculos redundantes
    """
    position, survivors_grid = state
    x1, y1 = position
    
    # Encontrar sobrevivientes no rescatados
    remaining = []
    width = survivors_grid.width
    height = survivors_grid.height
    
    for x in range(width):
        for y in range(height):
            if survivors_grid[x][y]:
                remaining.append((x, y))
    
    if not remaining:
        return 0
    
    # Distancia al mas cercano
    minDist = float('inf')
    for survivor in remaining:
        x2, y2 = survivor
        dist = abs(x1 - x2) + abs(y1 - y2)
        minDist = min(minDist, dist)
    
    return minDist

### VERSION INICIAL GENERADA POR IA ###
"""def survivorHeuristic(state: Tuple[Tuple, Any], problem: MultiSurvivorProblem):
    # Desempaquetar el estado
    position, survivors_grid = state
    x1, y1 = position
    
    # Inicializar cache si no existe
    if not hasattr(problem, 'heuristicInfo'):
        problem.heuristicInfo = {}
    
    # Extraer todos los sobrevivientes del survivors_grid
    # survivors_grid es un Grid de booleanos (True = sobreviviente presente)
    # Queremos las posiciones donde survivors_grid[x][y] es True
    remaining = []
    
    # Obtener dimensiones del grid
    width = survivors_grid.width
    height = survivors_grid.height
    
    for x in range(width):
        for y in range(height):
            if survivors_grid[x][y]:  # Si hay sobreviviente no rescatado
                remaining.append((x, y))
    
    # Si no quedan sobrevivientes, el costo restante es 0
    if not remaining:
        return 0
    
    # Crear clave para cache
    # Ordenamos remaining para que sea consistente
    remaining_key = tuple(sorted(remaining))
    cache_key = (position, remaining_key)
    
    # Verificar cache
    if cache_key in problem.heuristicInfo:
        return problem.heuristicInfo[cache_key]
    
    # HEURÍSTICA: Minimum Spanning Tree (MST) con distancia Manhattan
    # Usamos Manhattan porque es admisible (costo mínimo por paso = 1)
    # Aunque el grid tiene costos variables, el mínimo es 1, así que Manhattan es cota inferior
    
    # Puntos a conectar: posición actual + sobrevivientes restantes
    points = [position] + list(remaining)
    n = len(points)
    
    # Construir matriz de distancias Manhattan
    dist = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            xi, yi = points[i]
            xj, yj = points[j]
            d = abs(xi - xj) + abs(yi - yj)
            dist[i][j] = d
            dist[j][i] = d
    
    # Algoritmo de Prim para MST
    visited = {0}  # Empezamos desde la posición actual (índice 0)
    unvisited = set(range(1, n))
    mst_cost = 0
    
    import heapq
    heap = []
    
    # Inicializar con conexiones desde el nodo 0
    for j in unvisited:
        heapq.heappush(heap, (dist[0][j], 0, j))
    
    while unvisited and heap:
        cost, src, dest = heapq.heappop(heap)
        
        if dest in visited:
            continue
        
        mst_cost += cost
        visited.add(dest)
        unvisited.remove(dest)
        
        # Agregar nuevas conexiones desde el nodo recién visitado
        for j in unvisited:
            heapq.heappush(heap, (dist[dest][j], dest, j))
    
    # Guardar en cache
    problem.heuristicInfo[cache_key] = mst_cost
    
    return mst_cost
"""
### VERSION CORREGIDA DEL CODIGO ELIMINANDO CODIGO INNECESARIO Y RENOMBRANDO VARIABLES ###
def survivorHeuristicOptimized(state: Tuple[Tuple, Any], problem: MultiSurvivorProblem):
    """
    Your heuristic for the MultiSurvivorProblem.

    state: (position, survivors_grid) where survivors_grid is a Grid of booleans
           (True = survivor still present, False = already rescued)
    problem: MultiSurvivorProblem instance

    This must be admissible and preferably consistent.

    Hints:
    - Use problem.heuristicInfo to cache expensive computations
    - Go with some simple heuristics first, then build up to more complex ones
    - Consider: distance to nearest survivor + MST of remaining survivors
    - Balance heuristic strength vs. computation time (do experiments!)
    """
    # Desempaquetar el estado
    position, survivors_grid = state
    
    # Extraer todos los sobrevivientes del survivors_grid
    remaining = []
    
    # Obtener dimensiones del layout
    width = survivors_grid.width
    height = survivors_grid.height
    
    for x in range(width):
        for y in range(height):
            if survivors_grid[x][y]:  # Si hay sobreviviente no rescatado
                remaining.append((x, y))
    
    # Si no quedan sobrevivientes, el costo restante es 0
    if not remaining:
        return 0
    
    # Crear clave para cache
    # Ordenamos remaining para que sea consistente
    remainingKey = tuple(sorted(remaining))
    cacheKey = (position, remainingKey)
    
    # Verificar cache
    if cacheKey in problem.heuristicInfo:
        return problem.heuristicInfo[cacheKey]
    
    # Heuristica: Minimum Spanning Tree (MST) con distancia Manhattan
    # Usamos Manhattan porque es admisible (El costo minimo es 1, por lo que nunca sobre estima)
    # Aunque el grid tiene costos variables, el minimo es 1, asi que Manhattan es cota inferior
    
    # Puntos a conectar: posición actual + sobrevivientes restantes
    points = [position] + list(remaining)
    n = len(points)
    
    # Construir matriz de distancias Manhattan
    dist = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            xi, yi = points[i]
            xj, yj = points[j]
            d = abs(xi - xj) + abs(yi - yj)
            dist[i][j] = d
            dist[j][i] = d
    
    # Algoritmo de Prim para MST
    visited = {0}  # Empezamos desde la posición actual (índice 0)
    unvisited = set(range(1, n))
    mstCost = 0
    
    import heapq
    heap = []
    
    # Inicializar con conexiones desde el nodo 0
    for j in unvisited:
        heapq.heappush(heap, (dist[0][j], 0, j))
    
    while unvisited and heap:
        cost, src, dest = heapq.heappop(heap)
        
        if dest in visited:
            continue
        
        mstCost += cost
        visited.add(dest)
        unvisited.remove(dest)
        
        # Agregar nuevas conexiones desde el nodo recién visitado
        for j in unvisited:
            heapq.heappush(heap, (dist[dest][j], dest, j))
    
    # Guardar en cache
    problem.heuristicInfo[cacheKey] = mstCost
    
    return mstCost