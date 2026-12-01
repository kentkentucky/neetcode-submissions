class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        pass
        # initialise partitions
        less = []
        equal = []
        greater = []

        # loop through nums
        for i in nums:
            if i < pivot:
                less.append(i)
            elif i == pivot:
                equal.append(i)
            else:
                greater.append(i)

        # return concatenated partitions
        return less + equal + greater   