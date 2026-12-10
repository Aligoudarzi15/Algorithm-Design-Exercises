
def making_change(coins, amount):
    coins.sort(reverse=True)

    result = []

    for coin in coins:
        count = amount // coin

        if count > 0:
            result.append((coin, count))
            amount %= coin

    if amount != 0:
        print("Exact change is not possible!")
        return

    total = 0

    print("Coins used:")

    for coin, count in result:
        print(coin, ":", count)
        total += count

    print("Total coins:", total)


coins = [1, 5, 10, 25]
amount = 63

making_change(coins, amount)
