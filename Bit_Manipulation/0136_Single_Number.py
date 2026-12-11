"""
Problem: 136. Single Number
Category: Bit Manipulation
Difficulty: Easy
You are given a non-empty array of integers nums. Every integer appears twice except for one.

Return the integer that appears only once.

You must implement a solution with 
O
(
n
)
O(n) runtime complexity and use only 
O
(
1
)
O(1) extra space.

Example 1:

Input: nums = [3,2,3]

Output: 2
Example 2:

Input: nums = [7,6,6,7,8]

Output: 8
Constraints:

1 <= nums.length <= 10000
-10000 <= nums[i] <= 10000
Time Complexity: O(n) - Recorremos el arreglo una sola vez aplicando XOR
Space Complexity: O(1) - Solo utilizamos una variable entera acumuladora
"""
from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        result = 0
        
        for num in nums:
            # Los números duplicados se cancelan entre sí (num ^ num = 0)
            result ^= num
            
        return result

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: [3, 2, 3] -> 3 ^ 2 ^ 3 = 2
    assert solution.singleNumber([3, 2, 3]) == 2, "Test 1 Falló"
    
    # Example 2: [7, 6, 6, 7, 8] -> 8
    assert solution.singleNumber([7, 6, 6, 7, 8]) == 8, "Test 2 Falló"
    
    # Casos límite: un solo elemento y números negativos
    assert solution.singleNumber([1]) == 1, "Test 3 Falló (un solo elemento)"
    assert solution.singleNumber([-4, -1, -4, 0, -1]) == 0, "Test 4 Falló (negativos y cero)"
    
    print("¡Todos los tests pasaron exitosamente!")