def searchInSortedArray(nums, target):
    """
    Search for a target value in a sorted array using binary search.
    
    :param nums: List[int] - A sorted array
    :param target: int - The target value to search for
    :return: int - The index of the target value if found, otherwise -1
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target: # if the middle element is equal to the target, we have found the target and return its index
            return mid
        elif nums[mid] < target: # if the middle element is less than the target, we know that the target must be in the right half of the array, so we move the left pointer to mid + 1
            left = mid + 1
        else: # if the middle element is greater than the target, we know that the target must be in the left half of the array, so we move the right pointer to mid - 1    
            right = mid - 1
            
    return -1

#one line intuition :
# Use binary search to efficiently find the target value in a sorted array by repeatedly dividing the search

#example usage withe dge cases:
if __name__ == "__main__":  
    # Test cases
    print(searchInSortedArray([1, 2, 3, 4, 5], 3))  # Output: 2
    print(searchInSortedArray([1, 2, 3, 4, 5], 6))  # Output: -1
    print(searchInSortedArray([], 1))                # Output: -1
    print(searchInSortedArray([1], 1))               # Output: 0
    print(searchInSortedArray([1], 2))               # Output: -1
