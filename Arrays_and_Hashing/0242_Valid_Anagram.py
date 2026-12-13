"""
Problem: 242. Valid Anagram
Category: Arrays & Hashing
Difficulty: Easy
Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.


Example 1:

Input: s = "racecar", t = "carrace"

Output: true

Example 2:

Input: s = "jar", t = "jam"

Output: false

Example 3:

Input: s = "x", t = "x"

Output: true

Constraints:

1 <= s.length, t.length <= 5 * 10^4
s and t consist of lowercase English letters.
Time Complexity: O(n) - Recorremos ambas cadenas de longitud n una sola vez
Space Complexity: O(1) - Aunque usamos diccionarios, el tamaño máximo está acotado a 26 letras minúsculas
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Si tienen distinta longitud, es imposible que sean anagramas -> O(1)
        if len(s) != len(t):
            return False

        count_s, count_t = {}, {}

        # Contamos la frecuencia de cada carácter en ambas cadenas simultáneamente
        for i in range(len(s)):
            count_s[s[i]] = count_s.get(s[i], 0) + 1
            count_t[t[i]] = count_t.get(t[i], 0) + 1

        # En Python, comparar dos diccionarios verifica que tengan las mismas llaves y valores
        return count_s == count_t

if __name__ == "__main__":
    solution = Solution()
    
    # Casos de prueba de la descripción
    assert solution.isAnagram("racecar", "carrace") == True, "Test 1 Falló"
    assert solution.isAnagram("jar", "jam") == False, "Test 2 Falló"
    assert solution.isAnagram("x", "x") == True, "Test 3 Falló"
    
    # Casos límite adicionales
    assert solution.isAnagram("anagram", "nagaram") == True, "Test 4 Falló"
    assert solution.isAnagram("ab", "a") == False, "Test 5 Falló (distinta longitud)"
    
    print("¡Todos los tests pasaron exitosamente!")