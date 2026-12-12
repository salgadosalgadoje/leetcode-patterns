"""
Problem: 48. Rotate Image
Category: Math & Geometry
Difficulty: Medium
Given a square n x n matrix of integers matrix, rotate it by 90 degrees clockwise.

You must rotate the matrix in-place. Do not allocate another 2D matrix and do the rotation.

Example 1:



Input: matrix = [
  [1,2],
  [3,4]
]

Output: [
  [3,1],
  [4,2]
]
Example 2:



Input: matrix = [
  [1,2,3],
  [4,5,6],
  [7,8,9]
]

Output: [
  [7,4,1],
  [8,5,2],
  [9,6,3]
]
Constraints:

n == matrix.length == matrix[i].length
1 <= n <= 20
-1000 <= matrix[i][j] <= 1000
Time Complexity: O(n^2) - Visitamos cada celda de la matriz n x n un número constante de veces
Space Complexity: O(1) - Todas las operaciones se realizan in-place sobre la matriz original
"""
from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        # Paso 1: Transponer la matriz (reflejo sobre la diagonal principal)
        # Iteramos c desde r + 1 para recorrer únicamente el triángulo superior
        # y evitar intercambiar los elementos dos veces
        for r in range(n):
            for c in range(r + 1, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        # Paso 2: Invertir cada fila horizontalmente
        for r in range(n):
            matrix[r].reverse()

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: Matriz 2x2
    matrix1 = [
        [1, 2],
        [3, 4]
    ]
    solution.rotate(matrix1)
    assert matrix1 == [
        [3, 1],
        [4, 2]
    ], "Test 1 Falló"
    
    # Example 2: Matriz 3x3
    matrix2 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    solution.rotate(matrix2)
    assert matrix2 == [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3]
    ], "Test 2 Falló"
    
    # Caso límite: Matriz 1x1
    matrix3 = [[42]]
    solution.rotate(matrix3)
    assert matrix3 == [[42]], "Test 3 Falló"
    
    print("¡Todos los tests pasaron exitosamente!")