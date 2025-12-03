class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        d = []
        for i in nums:
            if i > 0:
                d.append(i)

        if not d:
            return 1

        d = sorted(set(d))

        if d[0] > 1:
            return 1

        for i in range(1, len(d)):
            if d[i] - d[i-1] > 1:
                return d[i-1] + 1

        return d[-1] + 1