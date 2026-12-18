"""
Problem: 155. Min Stack
Category: Stack
Difficulty: Medium
Design a stack class that supports the push, pop, top, and getMin operations.

MinStack() initializes the stack object.
void push(int val) pushes the element val onto the stack.
void pop() removes the element on the top of the stack.
int top() gets the top element of the stack.
int getMin() retrieves the minimum element in the stack.
Each function should run in 
O
(
1
)
O(1) time.

Example 1:

Input: ["MinStack", "push", 1, "push", 2, "push", 0, "getMin", "pop", "top", "getMin"]

Output: [null,null,null,null,0,null,2,1]

Explanation:
MinStack minStack = new MinStack();
minStack.push(1);
minStack.push(2);
minStack.push(0);
minStack.getMin(); // return 0
minStack.pop();
minStack.top();    // return 2
minStack.getMin(); // return 1
Constraints:

-2^31 <= val <= 2^31 - 1.
pop, top and getMin will always be called on non-empty stacks.
At most 
3
∗
10
4
3∗10 
4
  calls will be made to push, pop, top, and getMin.
Time Complexity: O(1) para todas las operaciones (push, pop, top, getMin)
Space Complexity: O(n) - En el peor caso almacenamos n elementos en ambas pilas
"""

class MinStack:
    def __init__(self):
        # Pila principal para los valores
        self.stack = []
        # Pila auxiliar que registra el mínimo histórico en cada profundidad
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        # El nuevo mínimo es el menor entre 'val' y el mínimo anterior en min_stack
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]

if __name__ == "__main__":
    # Secuencia de pruebas del Example 1
    minStack = MinStack()
    minStack.push(1)
    minStack.push(2)
    minStack.push(0)
    assert minStack.getMin() == 0, "Test 1 Falló: el mínimo debería ser 0"
    
    minStack.pop()
    assert minStack.top() == 2, "Test 2 Falló: el tope debería ser 2"
    assert minStack.getMin() == 1, "Test 3 Falló: el mínimo debería ser 1"
    
    # Caso límite: valores mínimos duplicados y negativos
    minStack2 = MinStack()
    minStack2.push(-2)
    minStack2.push(0)
    minStack2.push(-2)
    assert minStack2.getMin() == -2, "Test 4 Falló"
    minStack2.pop()
    assert minStack2.getMin() == -2, "Test 5 Falló (el duplicado debe conservar el mínimo)"
    
    print("¡Todos los tests pasaron exitosamente!")
