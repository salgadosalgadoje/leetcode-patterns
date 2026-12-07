"""
Problem: 70. Climbing Stairs
Category: 1-D Dynamic Programming
Difficulty: Easy
You are given an integer n representing the number of steps to reach the top of a staircase. You can climb with either 1 or 2 steps at a time.

Return the number of distinct ways to climb to the top of the staircase.

Example 1:

Input: n = 2

Output: 2
Explanation:

1 + 1 = 2
2 = 2
Example 2:

Input: n = 3

Output: 3
Explanation:

1 + 1 + 1 = 3
1 + 2 = 3
2 + 1 = 3
Constraints:

1 <= n <= 45

Time Complexity: O(n) - Un solo bucle lineal hasta n
Space Complexity: O(1) - Solo almacenamos dos variables de estado en lugar de un arreglo completo
"""

class Solution:
    def climbStairs(self, n: int) -> int:
        # Casos base: para 1 o 2 escalones, el número de formas es igual a n
        if n <= 2:
            return n

        # Representan las formas de llegar a los dos escalones anteriores:
        # prev2 -> escalón (i - 2), inicialmente escalón 1 (1 forma)
        # prev1 -> escalón (i - 1), inicialmente escalón 2 (2 formas)
        prev2, prev1 = 1, 2

        for _ in range(3, n + 1):
            current = prev1 + prev2
            # Deslizamos las variables un escalón hacia arriba
            prev2 = prev1
            prev1 = current

        return prev1

if __name__ == "__main__":
    solution = Solution()
    
    # Casos de prueba de la descripción
    assert solution.climbStairs(2) == 2, "Test 1 Falló"
    assert solution.climbStairs(3) == 3, "Test 2 Falló"
    
    # Casos límite y valores mayores
    assert solution.climbStairs(1) == 1, "Test 3 Falló (límite inferior)"
    assert solution.climbStairs(5) == 8, "Test 4 Falló"
    assert solution.climbStairs(45) == 1836311903, "Test 5 Falló (límite superior)"
    
    print("¡Todos los tests pasaron exitosamente!")