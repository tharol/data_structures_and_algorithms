def max_profit(prices):
    lowest = float('inf')                 # cheapest price seen so far
    best = 0                              # best profit so far
    for price in prices:
        lowest = min(lowest, price)       # is today cheaper to buy?
        best = max(best, price - lowest)  # profit if I sell today
    return best


if __name__ == '__main__':

    prices = [7,1,5,3,6,4]
    print(max_profit(prices))
