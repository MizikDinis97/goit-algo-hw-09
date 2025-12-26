from typing import Dict, List

# Номінали монет (можна змінити під свою систему)
COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins: List[int] = None) -> Dict[int, int]:
    """
    Жадібний алгоритм видачі решти.
    Повертає словник {номінал: кількість} для заданої суми.
    Алгоритм завжди спочатку бере найбільші монети.
    """
    if coins is None:
        coins = COINS

    # Сортуємо монети від більшого до меншого
    coins = sorted(coins, reverse=True)

    result: Dict[int, int] = {}

    for coin in coins:
        if amount == 0:
            break
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount -= coin * count

    if amount != 0:
        # Якщо після проходу сума не стала 0, цією системою монет її не набрати
        raise ValueError("Суму неможливо набрати заданими монетами (greedy).")

    return result


def find_min_coins(amount: int, coins: List[int] = None) -> Dict[int, int]:
    """
    Алгоритм динамічного програмування для знаходження мінімальної
    кількості монет, необхідних для формування суми.
    Повертає словник {номінал: кількість}.
    """
    if coins is None:
        coins = COINS

    INF = float("inf")
    # dp[s] — мінімальна кількість монет для суми s
    dp = [INF] * (amount + 1)
    # prev_coin[s] — якою монетою ми добралися до суми s
    prev_coin = [-1] * (amount + 1)

    dp[0] = 0  # 0 монет, щоб набрати суму 0

    # Заповнюємо dp для всіх сум від 1 до amount
    for s in range(1, amount + 1):
        for coin in coins:
            if coin <= s and dp[s - coin] + 1 < dp[s]:
                dp[s] = dp[s - coin] + 1
                prev_coin[s] = coin

    if dp[amount] == INF:
        raise ValueError("Суму неможливо набрати заданими монетами (DP).")

    # Відновлюємо розклад монет
    result: Dict[int, int] = {}
    cur = amount
    while cur > 0:
        coin = prev_coin[cur]
        if coin == -1:
            # Теоретично не повинно траплятися, якщо dp[amount] != INF
            raise RuntimeError("Помилка при відновленні результату (DP).")
        result[coin] = result.get(coin, 0) + 1
        cur -= coin

    return result


# Демонстрація роботи

if __name__ == "__main__":
    amount = 113

    print(f"Сума для видачі решти: {amount}")
    print("Номінали монет:", COINS)

    greedy_result = find_coins_greedy(amount)
    dp_result = find_min_coins(amount)

    # Для краси відсортуємо ключі
    greedy_sorted = dict(sorted(greedy_result.items(), reverse=True))
    dp_sorted = dict(sorted(dp_result.items(), reverse=True))

    print("\nЖадібний алгоритм (find_coins_greedy):")
    print(greedy_sorted)
    print("Кількість монет (greedy):", sum(greedy_sorted.values()))

    print("\nДинамічне програмування (find_min_coins):")
    print(dp_sorted)
    print("Кількість монет (DP):", sum(dp_sorted.values()))
