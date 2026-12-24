class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        self.prefix = [0]
        for num in arr:
            self.prefix.append(self.prefix[-1]+num)
        
        result = 0
        for i in range(1,len(self.prefix)):
            if i%2 != 0:
                result += self.sum_of_array(i)
        return result
                

    def sum_of_array(self,i_p):
        result ,j= 0,0
        counter = i_p
        for i in range(i_p,len(self.prefix)):
            result += self.prefix[counter]-self.prefix[j]
            j+=1
            counter+=1
        return result

            

        
        


    