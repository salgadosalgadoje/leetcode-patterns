"""
Problem: 3. Longest Substring Without Repeating Characters
Category: Sliding Window
Difficulty: Medium
Given a string s, find the length of the longest substring without duplicate characters.

A substring is a contiguous sequence of characters within a string.


Example 1:

Input: s = "zxyzxyz"

Output: 3
Explanation: The string "xyz" is the longest without duplicate characters.


Example 2:

Input: s = "xxxx"

Output: 1

Constraints:

0 <= s.length <= 50,000
s may consist of printable ASCII characters.
Time Complexity: O(n) - Cada carácter entra y sale del conjunto como máximo una vez (2n operaciones)
Space Complexity: O(min(n, m)) - Donde n es la longitud del string y m el tamaño del alfabeto (ASCII imprimible = 95)
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            # Si encontramos un carácter duplicado, contraemos la ventana desde la izquierda
            # hasta eliminar la primera aparición de s[right]
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            # Añadimos el carácter actual a la ventana válida y actualizamos el máximo
            char_set.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length

if __name__ == "__main__":
    solution = Solution()
    
    # Casos de prueba de la descripción
    assert solution.lengthOfLongestSubstring("zxyzxyz") == 3, "Test 1 Falló"
    assert solution.lengthOfLongestSubstring("xxxx") == 1, "Test 2 Falló"
    
    # Casos clásicos de LeetCode
    assert solution.lengthOfLongestSubstring("abcabcbb") == 3, "Test 3 Falló"
    assert solution.lengthOfLongestSubstring("pwwkew") == 3, "Test 4 Falló"
    
    # Casos límite: cadena vacía, espacios y caracteres especiales
    assert solution.lengthOfLongestSubstring("") == 0, "Test 5 Falló (cadena vacía)"
    assert solution.lengthOfLongestSubstring(" ") == 1, "Test 6 Falló (espacio único)"
    assert solution.lengthOfLongestSubstring("a b!c@a") == 6, "Test 7 Falló (ASCII imprimible)"
    
    print("¡Todos los tests pasaron exitosamente!")