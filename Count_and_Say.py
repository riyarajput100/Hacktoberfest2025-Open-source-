class Solution:
    def countAndSay(self, n: int) -> str:
        ans = "1"
        
        for i in range(2, n + 1):
            lastString = ans
            l = len(ans)
            j = 0
            ans = ""
            
            while j < l:
                count = j
                while count < l and lastString[j] == lastString[count]:
                    count += 1
                
                ans += str(count - j) + lastString[j]
                j = count
            
        return ans
