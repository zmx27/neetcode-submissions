class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set) # track cols seen in col c
        rows = defaultdict(set) # tracks rows seen in row c
        box = defaultdict(set) # tracks digits in 3x3 box 

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == '.':
                    continue
                
                num = board[r][c]
                # check cols, rows, box
                if num in cols[c] or num in rows[r] or num in box[(r//3, c//3)]:
                    return False
                cols[c].add(num)
                rows[r].add(num)
                box[(r//3, c//3)].add(num)

        return True