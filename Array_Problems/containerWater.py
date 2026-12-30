from git import List

def containerWithMostWater(heights:List[int]) -> int:
    maxArea= 0
    length = 0

    l, r = 0 , len(heights) - 1

    while l<r:
        length = min(heights[l], heights[r])
        breadth = r - l
        currentArea = length * breadth
        maxArea = max(maxArea, currentArea)

        if heights[l] <=heights[r]:
            l= l+1
        else:
            r= r-1
    return maxArea


#exampple usage of all edge cases
heights1 = [1,8,6,2,5,4,8,3,7]
heights2 = [1,1]
heights3 = [4,3,2,1,4]
heights4 = [1,2,1]
print(containerWithMostWater(heights1)) # Output: 49
print(containerWithMostWater(heights2)) # Output: 1
print(containerWithMostWater(heights3)) # Output: 16        


#simpe steps pseudocode to remeber the logic of the code
#1. Start with 2 pointer at both ends of the array
#2. Store maxArea in variable , maxArea=0
          # length = r-l
          #breadth = min(heights[l], heights[r])
          #currentArea = length * breadth
          #maxArea = max(maxArea, currentArea)
#3. Move the pointer with smaller height towards the other pointer  
            #if heights[l] <= heights[r]:
                #l = l + 1
            #else:
                #r = r - 1      
                