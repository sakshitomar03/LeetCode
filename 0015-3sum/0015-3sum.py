class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        ##--------BRUTE FORCE 
        # i = 0
        # ans = set() #used a set to handle duplicate combinations

        # for i in range(len(nums)-2):
        #     for j in range(i+1, len(nums)-1): #did mistake in this loop as i was running all the loops till len(nums)-2, which in turn would not let k reach the last element, need to keep this in mind
        #         for k in range(j+1, len(nums)):
        #             if (nums[i]+nums[j]+nums[k]) == 0:
        #                 ans.add(tuple(sorted([nums[i], nums[j], nums[k]]))) #we used tuple bcoz we cannot add list to the set as lists are mutable & unhashable as compared to tuples which is immutable & hashable

        # return [list(x) for x in ans]

        ##---DOUBLE POINTERS
        nums = sorted(nums)
        ans = []

        for i in range(len(nums)-2):
            if i>0 and nums[i] == nums[i-1]:
                continue #skip duplicate i values
            left = i+1
            right = len(nums)-1
            while left < right:
                total = nums[i]+nums[left]+nums[right]

                if total == 0:
                    ans.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left]==nums[left-1]:
                        left += 1
                    while left < right and nums[right]==nums[right+1]:
                        right -= 1
                elif total < 0:
                    left +=1
                else:
                    right -= 1

        return ans