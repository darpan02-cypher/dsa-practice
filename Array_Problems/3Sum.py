def threeSum(nums):
    nums.sort()
    result = [] # result list to store the triplets
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]: # i>0 means we are not at the first element
            # Skip duplicate elements to avoid duplicate triplets in the result
            continue
        left, right = i + 1, len(nums) - 1 # Initialize two pointers, left and right, starting from the next element after i and the last element of the array respectively
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                # Skip duplicate elements for left pointer
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                # Skip duplicate elements for right pointer     
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
    return result