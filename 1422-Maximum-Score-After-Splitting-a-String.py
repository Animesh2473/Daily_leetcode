class Solution:
    def maxScore(self, s: str) -> int:
        res = []
        for i in range(len(s)-1):
            left = s[:i+1]
            right = s[i+1:]
            left_score,right_score = 0,0
            for num in left:
                if num == '0':
                    left_score += 1
            for num in right:
                if num == '1':
                    right_score += 1
            res.append(left_score + right_score)
        return max(res)
            


        
