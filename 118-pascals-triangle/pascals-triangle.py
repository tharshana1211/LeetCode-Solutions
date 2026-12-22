class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        l=[]
        for i in range(numRows):
            r=[]
            c=1
            for j in range(i+1):
                r.append(c)
                c=c*(i-j)//(j+1)
            l.append(r)
        return l
        