"""
Problem: 167. Two Sum II - Input Array Is Sorted (Two Integer Sum II)
Category: Two Pointers
Difficulty: Medium
Given an array of integers numbers that is sorted in non-decreasing order.

Return the indices (1-indexed) of two numbers, [index1, index2], such that they add up to a given target number target and index1 < index2. Note that index1 and index2 cannot be equal, therefore you may not use the same element twice.

There will always be exactly one valid solution.

Your solution must use O(1)
O(1) additional space.

Example 1:

Input: numbers = [1,2,3,4], target = 3

Output: [1,2]
Explanation:
The sum of 1 and 2 is 3. Since we are assuming a 1-indexed array, index1 = 1, index2 = 2. We return [1, 2].

Constraints:

2 <= numbers.length <= 30000
-1000 <= numbers[i] <= 1000
-1000 <= target <= 1000
Time Complexity: O(n) - En el peor caso recorremos el arreglo una sola vez desde los extremos hacia el centro
Space Complexity: O(1) - Solo utilizamos dos punteros enteros en memoria
"""
from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            current_sum = numbers[left] + numbers[right]

            if current_sum > target:
                # La suma es muy grande; retrocedemos el puntero derecho para reducirla
                right -= 1
            elif current_sum < target:
                # La suma es muy pequeña; avanzamos el puntero izquierdo para aumentarla
                left += 1
            else:
                # Retornamos los índices en formato 1-indexed según el enunciado
                return [left + 1, right + 1]

        return []

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: 1 + 2 = 3 -> índices [1, 2]
    assert solution.twoSum([1, 2, 3, 4], 3) == [1, 2], "Test 1 Falló"
    
    # Casos clásicos de LeetCode
    assert solution.twoSum([2, 7, 11, 15], 9) == [1, 2], "Test 2 Falló"
    assert solution.twoSum([2, 3, 4], 6) == [1, 3], "Test 3 Falló"
    
    # Caso límite: números negativos y ceros
    assert solution.twoSum([-1, 0], -1) == [1, 2], "Test 4 Falló (números negativos)"
    assert solution.twoSum([-5, -3, 0, 2, 4, 8], 1) == [2, 5], "Test 5 Falló"
    
    print("¡Todos los tests pasaron exitosamente!")