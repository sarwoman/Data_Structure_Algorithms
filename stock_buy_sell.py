
prices = [7,1,5,3,6,4]

max_profit = 0
bestbuy = prices[0]

for i in range(1,len(prices)):

    if prices[i] > bestbuy:
        max_profit = max(max_profit,prices[i]-bestbuy)

    bestbuy = min(bestbuy,prices[i])

print(max_profit)


    
