from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    num = {}
    for i, number in enumerate(nums):
        complement = target - number
        if complement in num:
            return [num[complement], i]
        num[number] = i
    return []
