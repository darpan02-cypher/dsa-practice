def bestTimeBuySell(prices):
    max_profit = 0
    current_max = 0

    for i in range(len(prices)-1, -1, -1): # Iterate backwards through the prices list as we want to find the maximum selling price after the buying price
        current_max = max(current_max, prices[i])
        potential_profit = current_max - prices[i]  # using potential profit as the difference between the current maximum selling price and the current buying price
        max_profit = max(max_profit, potential_profit)  
    return max_profit   

#Example usage using all edge test cases
print(bestTimeBuySell([7, 1, 5, 3, 6, 4])) ## Output: 5 because buy at 1 and sell at 6  

#easier pseudocode for the above code -- time complexity is O(n) and space complexity is O(1)
#1. Initialize max_profit and current_max to 0
#2. Iterate through the prices list backwards--backwards because we want to find the maximum selling price after the buying price.
#3. Update current_max to be the maximum of current_max and the current price
#4. Calculate potential_profit as the difference between current_max and the current price
#5. Update max_profit to be the maximum of max_profit and potential_profit  \