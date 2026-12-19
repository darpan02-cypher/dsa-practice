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
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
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
    