# class Solution(object):
#     def maxProfit(self, prices):
#         re = [0]
#         for i in range(len(prices)):
#             for j in range(i + 1, len(prices)):
#                 if prices[j] > prices[i]:
#                     re.append(prices[j] - prices[i])
#         return max(re)


class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price

        return max_profit