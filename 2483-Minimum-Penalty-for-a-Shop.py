class Solution:
    def bestClosingTime(self, customers: str) -> int:
        hour_val = 0
        res = []
        while hour_val != len(customers)+1:
            total_penalty = 0
            for i in range(len(customers)):
                if i < hour_val:
                    if customers[i] == 'N':
                        total_penalty += 1
                else:
                    if customers[i] == 'Y':
                        total_penalty += 1
            res.append(total_penalty)
            hour_val +=1
        
        result = res.index(min(res))

        return result