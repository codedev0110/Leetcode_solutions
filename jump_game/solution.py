class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        pos = 0

        for _ in range(n):
            step = nums[pos]
            if step == 0 and pos < n - 1:
                return False

            next_pos = pos
            best_reach = pos

            for i in range(pos + 1, min(pos + step + 1, n)):
                if i + nums[i] > best_reach:
                    best_reach = i + nums[i]
                    next_pos = i

            pos = next_pos

            if pos >= n - 1:
                return True

        return False

        