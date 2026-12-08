class Solution:
    def judgeCircle(self, moves: str) -> bool:
        def countCheck(moves, val):
            count=0
            for i in range(len(moves)):
                if moves[i]==val:
                    count=count+1
            return count
        if countCheck(moves, 'L')==countCheck(moves, 'R') and countCheck(moves, 'U')==countCheck(moves, 'D'):
            return True
        else:
            return False