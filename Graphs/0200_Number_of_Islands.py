"""
Problem: 200. Number of Islands
Category: Graphs
Difficulty: Medium
Time Complexity: O(R * C) - Visitamos cada celda de la matriz de R filas por C columnas a lo sumo dos veces.
Space Complexity: O(R * C) - En el peor caso (toda la matriz es tierra), la pila de recursión alcanza R * C llamadas.
"""
from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        islands = 0

        def dfs(r: int, c: int) -> None:
            # Caso base: fuera de los límites de la cuadrícula o la celda ya es agua ('0')
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
                return

            # "Hundimos" la tierra actual marcándola como '0' para no volver a visitarla
            grid[r][c] = "0"

            # Exploramos recursivamente las 4 direcciones cardinales
            dfs(r + 1, c)  # Abajo
            dfs(r - 1, c)  # Arriba
            dfs(r, c + 1)  # Derecha
            dfs(r, c - 1)  # Izquierda

        # Recorremos cada celda de la matriz
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)

        return islands

if __name__ == "__main__":
    solution = Solution()
    
    # Example 1: 1 isla conectada
    grid1 = [
        ["0", "1", "1", "1", "0"],
        ["0", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    assert solution.numIslands(grid1) == 1, "Test 1 Falló"
    
    # Example 2: 4 islas separadas
    grid2 = [
        ["1", "1", "0", "0", "1"],
        ["1", "1", "0", "0", "1"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    assert solution.numIslands(grid2) == 4, "Test 2 Falló"
    
    # Caso límite: matriz llena de agua
    grid3 = [
        ["0", "0"],
        ["0", "0"]
    ]
    assert solution.numIslands(grid3) == 0, "Test 3 Falló"
    
    print("¡Todos los tests pasaron exitosamente!")