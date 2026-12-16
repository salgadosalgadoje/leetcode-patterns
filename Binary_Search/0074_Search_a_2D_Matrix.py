"""
Problem: 74. Search a 2D Matrix
Category: Binary Search
Difficulty: Medium
You are given an m x n 2-D integer array matrix and an integer target.

Each row in matrix is sorted in non-decreasing order.
The first integer of every row is greater than the last integer of the previous row.
Return true if target exists within matrix or false otherwise.

Can you write a solution that runs in O(log(m * n)) time?

Example 1:



Input: matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10

Output: true
Example 2:



Input: matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 15

Output: false
Constraints:

m == matrix.length
n == matrix[i].length
1 <= m, n <= 100
-10000 <= matrix[i][j], target <= 10000
Time Complexity: O(log(m * n)) - Búsqueda binaria directa sobre el espacio total de m * n elementos
Space Complexity: O(1) - No aplanamos ni copiamos la matriz; mapeamos índices en tiempo constante
"""
from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, (rows * cols) - 1

        while left <= right:
            mid = left + (right - left) // 2
            
            # Convertimos el índice 1D virtual a coordenadas 2D (fila, columna)
            mid_value = matrix[mid // cols][mid % cols]

            if mid_value == target:
                return True
            elif mid_value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: target = 10 -> True (ubicado en fila 1, columna 0)
    matrix1 = [
        [1, 2, 4, 8],
        [10, 11, 12, 13],
        [14, 20, 30, 40]
    ]
    assert solution.searchMatrix(matrix1, 10) == True, "Test 1 Falló"
    
    # Example 2: target = 15 -> False
    assert solution.searchMatrix(matrix1, 15) == False, "Test 2 Falló"
    
    # Casos límite: matriz 1x1 y búsqueda en los extremos exactos
    assert solution.searchMatrix([[5]], 5) == True, "Test 3 Falló (1x1 presente)"
    assert solution.searchMatrix([[5]], 2) == False, "Test 4 Falló (1x1 ausente)"
    assert solution.searchMatrix(matrix1, 1) == True, "Test 5 Falló (primer elemento)"
    assert solution.searchMatrix(matrix1, 40) == True, "Test 6 Falló (último elemento)"
    
    print("¡Todos los tests pasaron exitosamente!")
