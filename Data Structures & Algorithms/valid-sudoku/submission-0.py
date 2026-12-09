class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_map = {}
        square_map = {}
        for i in range(len(board)):
            col_map = {}
            for j in range(len(board[0])):
                current_val = board[i][j] 
                if current_val == '.': continue
                found_val = col_map.get(current_val,0)
                if found_val == 1: return False
                col_map[current_val] =1
        
        for i in range(len(board[0])):
            row_map = {}
            for j in range(len(board)):
                current_val = board[j][i] 
                if current_val == '.': continue
                found_val = row_map.get(current_val,0)
                if found_val == 1: return False
                row_map[current_val] =1
        
        for i in range(0,len(board[0]),3):
            for j in range(0, len(board),3):
                box_map = {}
                for b_row in range(i,i+3,1):
                    for c_row in range(j,j+3,1):
                        current_val = board[b_row][c_row]
                        if current_val == '.': continue
                        found_val = box_map.get(current_val,0)
                        if found_val == 1: return False
                        box_map[current_val] =1

                
        return True
                