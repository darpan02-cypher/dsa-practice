def twoSum(nums, target):
    compliment = 0 
    seen = {} #to map index and number useing dictionary as we have to return the index of the numbers that add up to target as per question

    for i, num in enumerate(nums):
        compliment = target- num
        if compliment in seen:
            return [seen[compliment], i] #return indexes as asked # if it was asked to return the numbers instead of indexes then we can return [compliment, num] instead of [seen[compliment], i]
        else:
            seen[num] = i # add the number and its index to the dictionary


#Example usage using all edge tet cases
print(twoSum([2, 7, 11, 15], 9)) ## Output: [0, 1] because nums[0] + nums[1] = 9
print(twoSum([3, 2, 4], 6)) ## Output: [1, 2] because nums[1] + nums[2] = 6
print(twoSum([3, 3], 6)) ## Output: [0, 1] because nums[0] + nums[1] = 6
print(twoSum([1, 2, 3, 4, 5], 10)) ## Output: None because there are no two numbers that add up to 10
print(twoSum([], 5)) ## Output: None because the list is empty
print(twoSum([1], 1)) ## Output: None because there is only one number in the list  


#simple easy to remember steps pseudocode for the logic of the code
#1. Create a dictionary to store the numbers and their indexes
#2. Loop through the list of numbers using enumerate to get both index and number
#3. Calculate the compliment of the current number by subtracting it from the target
#4. Check if the compliment is already in the dictionary
#5. If it is, return the index of the compliment and the current index
#6. If it is not, add the current number and its index to the dictionary
