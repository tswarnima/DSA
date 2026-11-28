
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        n = len(items)

        # Step 1: Find maximum factor and minimum price
        max_factor = 0
        min_price = float('inf')

        for factor, price in items:
            max_factor = max(max_factor, factor)
            min_price = min(min_price, price)

        # Step 2: Count frequency of each factor
        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        # Step 3: Count items having multiple of each factor
        for i in range(1, max_factor + 1):
            for j in range(i * 2, max_factor + 1, i):
                freq[i] += freq[j]

        # Step 4: Sort items by price
        items.sort(key=lambda x: x[1])

        ans = 0

        # Step 5: Buy items that give 2 copies
        for factor, price in items:

            if price > 2 * min_price:
                break

            free_items = freq[factor] - 1

            if free_items == 0:
                continue

            # Number of profitable copies we can buy
            take = min(free_items, budget // price)

            ans += take * 2
            budget -= take * price

        # Step 6: Spend remaining budget on cheapest items
        ans += budget // min_price

        return ans
