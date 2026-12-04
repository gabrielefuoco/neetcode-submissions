class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        u, d = 0, len(matrix)      # Puntatori per le righe (up, down)
        l, r = 0, len(matrix[0])   # Puntatori per le colonne (left, right)

        # 1. Prima Binary Search: individua l'unica riga che può contenere target
        row = -1
        while u < d:
            mid_row = (u + d) // 2
            if matrix[mid_row][0] <= target <= matrix[mid_row][-1]:
                row = mid_row
                break
            elif target < matrix[mid_row][0]:
                d = mid_row
            else:
                u = mid_row + 1

        # Nessuna riga ha un intervallo compatibile con target
        if row == -1:
            return False

        # 2. Seconda Binary Search: cerca target dentro la riga trovata
        while l < r:
            mid_col = (l + r) // 2
            if matrix[row][mid_col] == target:
                return True
            elif matrix[row][mid_col] > target:
                r = mid_col
            else:
                l = mid_col + 1

        return False