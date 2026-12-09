"""
Problem: 53. Maximum Subarray
Category: Greedy (Kadane's Algorithm)
Difficulty: Medium
Given an array of integers nums, find the subarray with the largest sum and return the sum.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:

Input: nums = [2,-3,4,-2,2,1,-1,4]

Output: 8
Explanation: The subarray [4,-2,2,1,-1,4] has the largest sum 8.

Example 2:

Input: nums = [-1]

Output: -1
Constraints:

1 <= nums.length <= 100,000
-10,000 <= nums[i] <= 10,000
Time Complexity: O(n) - Recorremos el arreglo una sola vez
Space Complexity: O(1) - Solo utilizamos dos variables escalares en memoria
"""
from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Inicializamos max_sum con el primer elemento para manejar correctamente
        # arreglos donde todos los números son negativos (ej. Example 2: [-1])
        max_sum = nums[0]
        current_sum = 0

        for num in nums:
            # Si el acumulado previo es negativo, es mejor descartarlo y empezar de cero
            if current_sum < 0:
                current_sum = 0
            
            current_sum += num
            max_sum = max(max_sum, current_sum)

        return max_sum

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: Subarreglo óptimo [4, -2, 2, 1, -1, 4] -> suma = 8
    assert solution.maxSubArray([2, -3, 4, -2, 2, 1, -1, 4]) == 8, "Test 1 Falló"
    
    # Example 2: Un solo elemento negativo -> -1
    assert solution.maxSubArray([-1]) == -1, "Test 2 Falló"
    
    # Caso límite: Todos los elementos son negativos -> retorna el menos negativo (-2)
    assert solution.maxSubArray([-5, -2, -8, -3]) == -2, "Test 3 Falló"
    
    # Caso clásico de LeetCode -> [4, -1, 2, 1] = 6
    assert solution.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6, "Test 4 Falló"
    
    print("¡Todos los tests pasaron exitosamente!")