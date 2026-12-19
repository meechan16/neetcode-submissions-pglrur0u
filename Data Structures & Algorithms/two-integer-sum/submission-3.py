class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mapi = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in mapi:
                return [mapi[diff], i]
            mapi[nums[i]] = i
        return -1