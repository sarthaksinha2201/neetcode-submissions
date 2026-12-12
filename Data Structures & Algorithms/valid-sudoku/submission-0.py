class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                d = board[r][c]
                
                b = (r // 3) * 3 + (c // 3)

                if d in ".":
                    continue

                if d in rows[r] or d in columns[c] or d in boxes[b]:
                    return False

                rows[r].add(d)
                columns[c].add(d)
                boxes[b].add(d)
                
        return True                

        