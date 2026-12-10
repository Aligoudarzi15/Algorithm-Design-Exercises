
def coin_change(coins, amount):
    dp = [0] * (amount + 1)

    dp[0] = 1

    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]

    return dp[amount]


coins = [1, 2, 5]
amount = 5

result = coin_change(coins, amount)

print("Number of ways:", result)
