"""
Problem: 21. Merge Two Sorted Lists
Category: Linked List
Difficulty: Easy
You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted linked list and return the head of the new sorted linked list.

The new list should be made up of nodes from list1 and list2.

Example 1:



Input: list1 = [1,2,4], list2 = [1,3,5]

Output: [1,1,2,3,4,5]
Example 2:

Input: list1 = [], list2 = [1,2]

Output: [1,2]
Example 3:

Input: list1 = [], list2 = []

Output: []
Constraints:

0 <= The length of the each list <= 100.
-100 <= Node.val <= 100
Time Complexity: O(n + m) - Donde n y m son las longitudes de list1 y list2
Space Complexity: O(1) - Reutilizamos los nodos existentes cambiando únicamente sus punteros
"""
from typing import Optional, List

# Definición para un nodo de una lista enlazada simple.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Nodo ficticio para simplificar el manejo de la cabeza de la nueva lista
        dummy = ListNode()
        tail = dummy

        # Mientras ambas listas tengan nodos disponibles, comparamos y enlazamos el menor
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # Si aún quedan nodos en alguna de las dos listas, conectamos el resto directamente
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        # La cabeza real de la lista fusionada es dummy.next
        return dummy.next

# Funciones auxiliares para transformar listas de Python a Linked Lists y viceversa (para testing)
def list_to_linkedlist(elements: List[int]) -> Optional[ListNode]:
    if not elements:
        return None
    head = ListNode(elements[0])
    current = head
    for val in elements[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def linkedlist_to_list(head: Optional[ListNode]) -> List[int]:
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

if __name__ == "__main__":
    solution = Solution()

    # Example 1: [1, 2, 4] + [1, 3, 5] -> [1, 1, 2, 3, 4, 5]
    l1 = list_to_linkedlist([1, 2, 4])
    l2 = list_to_linkedlist([1, 3, 5])
    assert linkedlist_to_list(solution.mergeTwoLists(l1, l2)) == [1, 1, 2, 3, 4, 5], "Test 1 Falló"

    # Example 2: [] + [1, 2] -> [1, 2]
    l1 = list_to_linkedlist([])
    l2 = list_to_linkedlist([1, 2])
    assert linkedlist_to_list(solution.mergeTwoLists(l1, l2)) == [1, 2], "Test 2 Falló"

    # Example 3: [] + [] -> []
    l1 = list_to_linkedlist([])
    l2 = list_to_linkedlist([])
    assert linkedlist_to_list(solution.mergeTwoLists(l1, l2)) == [], "Test 3 Falló"

    print("¡Todos los tests pasaron exitosamente!")
