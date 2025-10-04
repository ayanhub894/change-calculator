denominations = [100, 50, 20, 10, 5, 1]

def generate_all_ways(remaining, denoms, idx=0, current=None, results=None):
    if current is None:
        current = [0] * len(denoms)
    if results is None:
        results = []
    if idx == len(denoms):
        if remaining == 0:
            results.append(current.copy())
        return results
    coin = denoms[idx]
    max_count = remaining // coin
    for cnt in range(max_count + 1):
        current[idx] = cnt
        generate_all_ways(remaining - cnt * coin, denoms, idx + 1, current, results)
    current[idx] = 0
    return results

number_paid = int(input("Enter the amount paid: "))
actual_amount = int(input("Enter the actual amount: "))

change = number_paid - actual_amount
if change < 0:
    print("Paid amount is less than actual amount: no ways.")
elif change == 0:
    print("No change required. One way: give nothing.")
print(generate_all_ways(change, denominations))

