class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}
        result = []
        for i, num in enumerate(nums):
            difference = target - num
            if difference in num_dict:
                result.append(num_dict[difference])
                result.append(i)
            else:
                num_dict[num] = i
        return result 