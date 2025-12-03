class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        f = 1
        k = k - 1  
        e = []
        z = []

        for g in range(1, n):
            f = f * g
            e.append(f)
            z.append(g)
        z.append(n)  

        y = []

        for i in e[::-1]:
            r = k // i
            y.append(z[r])
            z.pop(r)
            k = k % i

        y.append(z[0])  

        return "".join(map(str, y))
