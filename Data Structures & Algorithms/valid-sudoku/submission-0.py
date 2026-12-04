class Solution:
    def validList(self, l: List[str]) -> bool:
        visti = set()
        for num in l:
            if num == ".":
                continue
            if num in visti:
                return False
            visti.add(num)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 1. Controlla tutte e 9 le righe e le 9 colonne
        for i in range(9):
            riga = board[i]
            colonna = [board[r][i] for r in range(9)]
            if not self.validList(riga) or not self.validList(colonna):
                return False

        # 2. Controlla tutti e 9 i riquadri 3x3
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                box = [board[i][j] for i in range(r, r + 3) for j in range(c, c + 3)]
                if not self.validList(box):
                    return False

        return True