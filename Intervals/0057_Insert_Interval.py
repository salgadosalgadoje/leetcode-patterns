"""
Problem: 57. Insert Interval
Category: Intervals
Difficulty: Medium
Time Complexity: O(n) - Recorremos la lista de intervalos una sola vez
Space Complexity: O(n) - Para almacenar la lista de salida (O(1) en espacio auxiliar)
"""
from typing import List

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []

        for i in range(len(intervals)):
            # Caso 1: newInterval va estrictamente antes del intervalo actual (sin solapamiento)
            if newInterval[1] < intervals[i][0]:
                result.append(newInterval)
                return result + intervals[i:]

            # Caso 2: newInterval va estrictamente después del intervalo actual (sin solapamiento)
            elif newInterval[0] > intervals[i][1]:
                result.append(intervals[i])

            # Caso 3: Hay solapamiento; fusionamos ambos intervalos y seguimos evaluando
            else:
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]

        # Si el ciclo termina sin haber insertado newInterval (iba al final o la lista estaba vacía)
        result.append(newInterval)
        return result

if __name__ == "__main__":
    solution = Solution()

    # Example 1: Fusión múltiple -> [[1, 6]]
    assert solution.insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]], "Test 1a Falló"
    assert solution.insert([[1, 3], [4, 6]], [2, 5]) == [[1, 6]], "Test 1b Falló"

    # Example 2: Inserción limpia sin solapamiento -> [[1, 2], [3, 5], [6, 7], [9, 10]]
    assert solution.insert([[1, 2], [3, 5], [9, 10]], [6, 7]) == [[1, 2], [3, 5], [6, 7], [9, 10]], "Test 2 Falló"

    # Casos límite: lista vacía, extremos tocándose ([1, 2] y [2, 3]) e inserción al inicio
    assert solution.insert([], [5, 7]) == [[5, 7]], "Test 3 Falló (lista vacía)"
    assert solution.insert([[1, 2], [4, 5]], [2, 3]) == [[1, 3], [4, 5]], "Test 4 Falló (bordes tocándose)"
    assert solution.insert([[3, 5], [8, 10]], [1, 2]) == [[1, 2], [3, 5], [8, 10]], "Test 5 Falló (al inicio)"

    print("¡Todos los tests pasaron exitosamente!")