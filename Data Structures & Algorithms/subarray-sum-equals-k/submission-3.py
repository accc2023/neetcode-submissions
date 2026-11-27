class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        for i in range(1,len(nums)):
            nums[i] = nums[i-1] +nums[i]
        if len(nums) == 0: return 0
        if len(nums) == 1:
            if nums[0] == k:
                return 1
            else:
                return 0
        
        # left = 0
        # right = 1
        hashmap = defaultdict(int)
        for num in nums:
            if num == k:
                res += 1
            target = num - k
            if hashmap[target]:
                res += hashmap[target]
            hashmap[num] += 1
            # print(hashmap)
            # print(res)
        return res

            


        # nums.sort()


        # for i in range(0,len(nums)):
        #     for j in range(i, len(nums)):
        #         if i != j and nums[j] - nums[i] == k:
        #             res += 1
        #         if i == j and nums[i] == k:
        #             res+= 1
        return res
