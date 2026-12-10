import math
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        result=0
        n=len(columnTitle)
        n=n-1
        for ch in columnTitle:
            value=ord(ch)-64
            result=result+value*int(math.pow(26,n))
            n=n-1
        return result

