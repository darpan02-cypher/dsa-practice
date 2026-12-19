def minInRotatedSortedArray(nums):
    """
    Find the minimum element in a rotated sorted array.
    
    :param nums: List[int] - A rotated sorted array
    :return: int - The minimum element in the array
    """
    if not nums:
        raise ValueError("Input array is empty")
    
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        # If mid element is greater than the rightmost element,
        # the minimum is in the right half
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            # Otherwise, the minimum is in the left half (including mid)
            right = mid # just move right to mid, because mid could be the minimum element
            
    return nums[left]

#one line intuition :
# The minimum element in a rotated sorted array can be found using binary search by comparing the middle element with the rightmost element and adjusting the search boundaries accordingly.

#easier short pesudocode to rember easily :
# 1. Initialize two pointers, left and right, at the start and end of the array.
# 2. While left is less than right:
#    a. Calculate the mid index.
#    b. If the element at mid is greater than the element at right, move left to mid + 1 (the minimum is in the right half).
#    c. Otherwise, move right to mid (the minimum is in the left half, including mid).
# 3. Return the element at the left pointer, which is the minimum element in the rotated sorted array.
