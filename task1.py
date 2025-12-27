import time

# Набір монет, доступних для видачі решти
coins = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):
    """
    Функція жадібного алгоритму для видачі решти.
    Приймає суму amount і повертає словник з кількістю монет кожного номіналу.
    """
    result = {}
    # Проходимо по кожному номіналу монети, починаючи з найбільшого
    for coin in coins:
        # Якщо сума більше або дорівнює номіналу монети
        if amount >= coin:
            # Визначаємо кількість монет цього номіналу
            count = amount // coin
            # Додаємо в результат
            result[coin] = count
            # Зменшуємо суму на вартість виданих монет
            amount -= count * coin
    return result

def find_min_coins(amount):
    """
    Функція динамічного програмування для знаходження мінімальної кількості монет.
    Приймає суму amount і повертає словник з номіналами монет та їх кількістю.
    """
    # Ініціалізуємо масив для зберігання мінімальної кількості монет для кожної суми від 0 до amount
    # Значення float('inf') означає, що сума ще не досягнута
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0

    # Масив для зберігання останньої доданої монети для відновлення результату
    last_coin_used = [0] * (amount + 1)

    # Проходимо по всіх сумах від 1 до amount
    for i in range(1, amount + 1):
        # Перевіряємо кожну монету
        for coin in coins:
            # Якщо монета не перевищує поточну суму
            if i >= coin:
                # Якщо використання цієї монети дає меншу кількість монет, ніж було раніше
                if min_coins[i - coin] + 1 < min_coins[i]:
                    min_coins[i] = min_coins[i - coin] + 1
                    last_coin_used[i] = coin

    # Відновлюємо результат (які монети були використані)
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = last_coin_used[current_amount]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_amount -= coin

    return result

def compare_algorithms():
    """
    Функція для порівняння ефективності алгоритмів.
    """
    test_amounts = [113, 1000, 10000, 100000]

    print(f"{'Amount':<10} | {'Greedy Time (s)':<20} | {'DP Time (s)':<20}")
    print("-" * 55)

    for amount in test_amounts:
        # Вимірюємо час для жадібного алгоритму
        start_time = time.time()
        find_coins_greedy(amount)
        greedy_time = time.time() - start_time

        # Вимірюємо час для алгоритму динамічного програмування
        start_time = time.time()
        find_min_coins(amount)
        dp_time = time.time() - start_time

        print(f"{amount:<10} | {greedy_time:<20.6f} | {dp_time:<20.6f}")

if __name__ == "__main__":
    # Тестування на прикладі з завдання
    amount = 113
    print(f"Сума: {amount}")
    print(f"Жадібний алгоритм: {find_coins_greedy(amount)}")
    print(f"Динамічне програмування: {find_min_coins(amount)}")
    print("\nПорівняння ефективності:")
    compare_algorithms()
