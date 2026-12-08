"""
Problem: 62. Unique Paths
Category: 2-D Dynamic Programming
Difficulty: Medium
There is an m x n grid where you are allowed to move either down or to the right at any point in time.

Given the two integers m and n, return the number of possible unique paths that can be taken from the top-left corner of the grid (grid[0][0]) to the bottom-right corner (grid[m - 1][n - 1]).

You may assume the output will fit in a 32-bit integer.

Example 1:



Input: m = 3, n = 6

Output: 21
Example 2:

Input: m = 3, n = 3

Output: 6
Constraints:

1 <= m, n <= 100
Time Complexity: O(m * n) - Iteramos sobre cada celda de la cuadrícula de dimensiones m x n
Space Complexity: O(n) - Optimizamos la matriz 2D a un único arreglo unidimensional de tamaño n
"""

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Inicializamos la primera fila con 1s, ya que solo hay 1 forma de llegar
        # a cualquier celda de la fila superior (moviéndose únicamente a la derecha)
        row = [1] * n

        # Iteramos desde la segunda fila hasta la última (m - 1 veces)
        for _ in range(m - 1):
            # Recorremos las columnas desde la segunda (índice 1) hasta n - 1,
            # ya que la columna 0 siempre mantiene el valor 1
            for c in range(1, n):
                # row[c] (valor antes de actualizar) = caminos desde arriba
                # row[c - 1] (valor ya actualizado)   = caminos desde la izquierda
                row[c] = row[c] + row[c - 1]

        # La última posición contiene el total de caminos hacia la esquina inferior derecha
        return row[-1]

if __name__ == "__main__":
    solution = Solution()

    # Example 1: Cuadrícula 3x6 -> 21 caminos
    assert solution.uniquePaths(3, 6) == 21, "Test 1 Falló"

    # Example 2: Cuadrícula 3x3 -> 6 caminos
    assert solution.uniquePaths(3, 3) == 6, "Test 2 Falló"

    # Casos límite
    assert solution.uniquePaths(1, 1) == 1, "Test 3 Falló (cuadrícula 1x1)"
    assert solution.uniquePaths(1, 10) == 1, "Test 4 Falló (una sola fila)"
    assert solution.uniquePaths(7, 3) == 28, "Test 5 Falló (caso clásico LeetCode)"

    print("¡Todos los tests pasaron exitosamente!")