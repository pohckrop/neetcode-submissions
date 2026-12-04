class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hmap = {}

        for n in range(len(nums)):
            x = target - nums[n]
            if x in hmap:
                return [hmap[x],n]
            hmap[nums[n]]=n