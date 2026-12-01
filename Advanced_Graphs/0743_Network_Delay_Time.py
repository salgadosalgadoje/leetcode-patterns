"""
Problem: 743. Network Delay Time
Category: Advanced Graphs (Dijkstra's Algorithm)
Difficulty: Medium
You are given a network of n directed nodes, labeled from 1 to n. You are also given times, a list of directed edges where times[i] = (ui, vi, ti).

ui is the source node (an integer from 1 to n)
vi is the target node (an integer from 1 to n)
ti is the time it takes for a signal to travel from the source to the target node (an integer greater than or equal to 0).
You are also given an integer k, representing the node that we will send a signal from.

Return the minimum time it takes for all of the n nodes to receive the signal. If it is impossible for all the nodes to receive the signal, return -1 instead.

Example 1:



Input: times = [[1,2,1],[2,3,1],[1,4,4],[3,4,1]], n = 4, k = 1

Output: 3
Example 2:

Input: times = [[1,2,1],[2,3,1]], n = 3, k = 2

Output: -1
Constraints:

1 <= k <= n <= 100
1 <= times.length <= 1000

Time Complexity: O(E log V) - Donde E es el número de aristas (times) y V el número de nodos (n)
Space Complexity: O(V + E) - Para almacenar la lista de adyacencia y el min-heap
"""
import heapq
from collections import defaultdict
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # 1. Construimos la lista de adyacencia: nodo_origen -> [(nodo_destino, peso_tiempo), ...]
        edges = defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))

        # 2. Min-Heap que almacena tuplas de (tiempo_acumulado, nodo_actual)
        # Iniciamos en el nodo k con tiempo acumulado 0
        min_heap = [(0, k)]
        visited = set()
        max_time = 0

        # 3. Ejecutamos Dijkstra explorando siempre el camino con menor tiempo acumulado
        while min_heap:
            time, node = heapq.heappop(min_heap)

            # Si ya encontramos el camino más corto para este nodo, lo ignoramos
            if node in visited:
                continue

            visited.add(node)
            # Como el heap extrae en orden creciente, el último nodo visitado tendrá el tiempo máximo
            max_time = time

            # Relajamos las aristas salientes hacia sus vecinos
            for neighbor, weight in edges[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (time + weight, neighbor))

        # 4. Si visitamos todos los n nodos, retornamos el tiempo total; de lo contrario, hay nodos aislados
        return max_time if len(visited) == n else -1

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: Ruta 1 -> 2 -> 3 -> 4 toma 1 + 1 + 1 = 3 (más rápida que 1 -> 4 directa que toma 4)
    times1 = [[1, 2, 1], [2, 3, 1], [1, 4, 4], [3, 4, 1]]
    assert solution.networkDelayTime(times1, 4, 1) == 3, "Test 1 Falló"
    
    # Example 2: Desde el nodo 2 no se puede alcanzar el nodo 1 -> retorna -1
    times2 = [[1, 2, 1], [2, 3, 1]]
    assert solution.networkDelayTime(times2, 3, 2) == -1, "Test 2 Falló"
    
    # Caso límite: un solo nodo, señal parte de él mismo -> tiempo 0
    assert solution.networkDelayTime([[1, 1, 0]], 1, 1) == 0, "Test 3 Falló"
    
    print("¡Todos los tests pasaron exitosamente!")