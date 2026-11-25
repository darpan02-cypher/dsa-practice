def twoSum(nums, target):
    compliment = 0 
    seen = {} #to map index and number useing dictionary

    for i, num in enumerate(nums):
        compliment = target- num
        if compliment in seen:
            return [seen[compliment], i] #return indexes as asked
        else:
            seen[num] = i # add the number and its index to the dictionary


#Example usage using all edge tet cases
print(twoSum([2, 7, 11, 15], 9)) ## Output: [0, 1] because nums[0] + nums[1] = 9
print(twoSum([3, 2, 4], 6)) ## Output: [1, 2] because nums[1] + nums[2] = 6
print(twoSum([3, 3], 6)) ## Output: [0, 1] because nums[0] + nums[1] = 6
print(twoSum([1, 2, 3, 4, 5], 10)) ## Output: None because there are no two numbers that add up to 10
print(twoSum([], 5)) ## Output: None because the list is empty
print(twoSum([1], 1)) ## Output: None because there is only one number in the list  