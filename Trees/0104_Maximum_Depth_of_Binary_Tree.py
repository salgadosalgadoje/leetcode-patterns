"""
Problem: 104. Maximum Depth of Binary Tree
Category: Trees
Difficulty: Easy
Given the root of a binary tree, return its depth.

The depth of a binary tree is defined as the number of nodes along the longest path from the root node down to the farthest leaf node.

Example 1:



Input: root = [1,2,3,null,null,4]

Output: 3
Example 2:

Input: root = []

Output: 0
Constraints:

0 <= The number of nodes in the tree <= 100.
-100 <= Node.val <= 100
Time Complexity: O(n) - Visitamos cada nodo del árbol exactamente una vez
Space Complexity: O(h) - Donde h es la altura del árbol debido a la pila de recursión (O(n) en el peor caso, O(log n) si está balanceado)
"""
from typing import Optional, List
from collections import deque

# Definición para un nodo de un árbol binario.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Caso base: un árbol o subárbol vacío tiene profundidad 0
        if not root:
            return 0

        # Calculamos recursivamente la profundidad de ambos subárboles
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # Retornamos el máximo de ambos más 1 (contando el nodo actual)
        return 1 + max(left_depth, right_depth)

# Función auxiliar para convertir listas (formato LeetCode) a Árbol Binario (para testing)
def list_to_tree(elements: List[Optional[int]]) -> Optional[TreeNode]:
    if not elements or elements[0] is None:
        return None
    root = TreeNode(elements[0])
    queue = deque([root])
    i = 1
    while queue and i < len(elements):
        current = queue.popleft()
        if i < len(elements) and elements[i] is not None:
            current.left = TreeNode(elements[i])
            queue.append(current.left)
        i += 1
        if i < len(elements) and elements[i] is not None:
            current.right = TreeNode(elements[i])
            queue.append(current.right)
        i += 1
    return root

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: [1, 2, 3, null, null, 4] -> profundidad 3
    tree1 = list_to_tree([1, 2, 3, None, None, 4])
    assert solution.maxDepth(tree1) == 3, "Test 1 Falló"
    
    # Example 2: [] -> profundidad 0
    tree2 = list_to_tree([])
    assert solution.maxDepth(tree2) == 0, "Test 2 Falló"
    
    # Caso límite: un solo nodo [1] -> profundidad 1
    tree3 = list_to_tree([1])
    assert solution.maxDepth(tree3) == 1, "Test 3 Falló"
    
    # Caso clásico de LeetCode: [3, 9, 20, null, null, 15, 7] -> profundidad 3
    tree4 = list_to_tree([3, 9, 20, None, None, 15, 7])
    assert solution.maxDepth(tree4) == 3, "Test 4 Falló"
    
    print("¡Todos los tests pasaron exitosamente!")
