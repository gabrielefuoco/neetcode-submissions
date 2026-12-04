from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = deque()  # Salva gli INDICI dei candidati in ordine decrescente di valore

        for r in range(len(nums)):
            l = r - k + 1  # Estremo sinistro della finestra attuale

            # 1. Schiaccia dal fondo tutti gli indici con valore <= nums[r]
            # (essendo più vecchi e più piccoli, non saranno mai più il massimo)
            while q and nums[q[-1]] <= nums[r]:
                q.pop()

            # 2. Accoda l'indice corrente
            q.append(r)

            # 3. Appena la finestra ha raggiunto larghezza k, salva il massimo
            if r >= k - 1:
                # Se il massimo in testa è uscito a sinistra della finestra, rimuovilo in O(1)
                if q[0] < l:
                    q.popleft()

                # La testa q[0] punta sempre al massimo della finestra attuale
                res.append(nums[q[0]])

        return res