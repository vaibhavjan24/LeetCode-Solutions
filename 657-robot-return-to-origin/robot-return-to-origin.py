# class Solution:
#     def judgeCircle(self, moves: str) -> bool:
#         def countCheck(moves, val):
#             count=0
#             for i in range(len(moves)):
#                 if moves[i]==val:
#                     count=count+1
#             return count
#         if countCheck(moves, 'L')==countCheck(moves, 'R') and countCheck(moves, 'U')==countCheck(moves, 'D'):
#             return True
#         else:
#             return False

class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x = 0
        y = 0
        for move in moves:
            if move == 'R':
                x += 1
            elif move == 'L':
                x -= 1
            elif move == 'U':
                y += 1
            elif move == 'D':
                y -= 1
        return x == 0 and y == 0
