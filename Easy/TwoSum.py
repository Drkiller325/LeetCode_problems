from itertools import count
from operator import index

# my solution
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        x = {}
        check = False
        count = 0
        for num in nums:

            x[num] = target - num
            print(x)
            if num in x.values() and num == x[num] and check:
                result = [i for i, values in enumerate(nums) if values == num]
                if len(result) > 1:
                    return result
                else:
                    continue
            elif num in x.values() and check:
                return [nums.index(x[num]), nums.index(num)]
            check = True
            count += 1


# True solution using hashmap
class Solution2(object):
    def twoSum(self, nums, target):
        hashmap = {}
        # saves the index of each number in the map
        for i in range(len(nums)):
            complement = target - nums[i]
            print(hashmap)
            if complement in hashmap:
                return [hashmap[complement], i]
            hashmap[nums[i]] = i



