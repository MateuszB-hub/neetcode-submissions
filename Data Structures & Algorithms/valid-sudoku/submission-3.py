class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        boxes = defaultdict(set)

        # correction range is set to 9 and not len(board)
        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == '.': continue 
                # don't care for blanks/whitespaces
                # also added box instead of putting [r//3][c//3] since set was not subscriptable
                # had to use neetbot for the small edit otherwise code was good 
                box = (r//3, c//3)
                if d not in rows[r] and d not in columns[c] and d not in boxes[box]:
                    rows[r].add(d)
                    columns[c].add(d)
                    boxes[box].add(d)
                else: return False
        return True
