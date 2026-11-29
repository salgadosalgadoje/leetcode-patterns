"""
Problem: 703. Kth Largest Element in a Stream
Category: Heap / Priority Queue
Difficulty: Easy
Design a class to find the kth largest integer in a stream of values, including duplicates. E.g. the 2nd largest from [1, 2, 3, 3] is 3. The stream is not necessarily sorted.

Implement the following methods:

constructor(int k, int[] nums) Initializes the object given an integer k and the stream of integers nums.
int add(int val) Adds the integer val to the stream and returns the kth largest integer in the stream.
Example 1:

Input:
["KthLargest", [3, [1, 2, 3, 3]], "add", [3], "add", [5], "add", [6], "add", [7], "add", [8]]

Output:
[null, 3, 3, 3, 5, 6]

Explanation:
KthLargest kthLargest = new KthLargest(3, [1, 2, 3, 3]);
kthLargest.add(3);   // return 3
kthLargest.add(5);   // return 3
kthLargest.add(6);   // return 3
kthLargest.add(7);   // return 5
kthLargest.add(8);   // return 6
Constraints:

1 <= k <= 1000
0 <= nums.length <= 1000
-1000 <= nums[i] <= 1000
-1000 <= val <= 1000
There will always be at least k integers in the stream when you search for the kth integer.
Time Complexity: 
    - __init__: O(n log n) en el peor caso al construir y podar el heap (o O(n + (n-k) log n))
    - add: O(log k) por cada inserción
Space Complexity: O(k) - El heap nunca almacena más de k elementos en memoria
"""
import heapq
from typing import List

class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.min_heap = nums
        
        # Convertimos la lista en un Min-Heap válido in-place en tiempo O(n)
        heapq.heapify(self.min_heap)
        
        # Descartamos los elementos más pequeños hasta quedarnos exactamente con los k mayores
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)

    def add(self, val: int) -> int:
        # Insertamos el nuevo valor en el Min-Heap -> O(log k)
        heapq.heappush(self.min_heap, val)
        
        # Si superamos el límite de k elementos, expulsamos el menor de todos -> O(log k)
        if len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)
            
        # La cima del Min-Heap (índice 0) es siempre el k-ésimo elemento más grande -> O(1)
        return self.min_heap[0]

if __name__ == "__main__":
    # Secuencia de pruebas del Example 1
    kthLargest = KthLargest(3, [1, 2, 3, 3])
    
    assert kthLargest.add(3) == 3, "Test 1 Falló: debería retornar 3"
    assert kthLargest.add(5) == 3, "Test 2 Falló: debería retornar 3"
    assert kthLargest.add(6) == 3, "Test 3 Falló: debería retornar 3"
    assert kthLargest.add(7) == 5, "Test 4 Falló: debería retornar 5"
    assert kthLargest.add(8) == 6, "Test 5 Falló: debería retornar 6"
    
    # Caso límite adicional: lista inicial vacía (0 <= nums.length)
    kthLargestEmpty = KthLargest(1, [])
    assert kthLargestEmpty.add(-3) == -3, "Test 6 Falló: debería retornar -3"
    assert kthLargestEmpty.add(-2) == -2, "Test 7 Falló: debería retornar -2"
    
    print("¡Todos los tests pasaron exitosamente!")