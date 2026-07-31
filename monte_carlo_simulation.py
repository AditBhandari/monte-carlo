import random
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# Step 1: Generate a single simulated price path (random walk)
# ---------------------------------------------------------
def generate_prices(days=100, start_price=100, drift=0.0, volatility=0.02):
    prices = [start_price]
    for _ in range(days - 1):
        change_percent = random.uniform(-volatility, volatility) + drift
        new_price = prices[-1] * (1 + change_percent)
        prices.append(new_price)
    return prices

# ---------------------------------------------------------
# Step 2: Run many simulations and collect final prices
# ---------------------------------------------------------
def run_monte_carlo(num_simulations=5000, days=100, drift=0.0005, volatility=0.02, start_price=100):
    all_final_prices = []
    for _ in range(num_simulations):
        path = generate_prices(days=days, start_price=start_price, drift=drift, volatility=volatility)
        all_final_prices.append(path[-1])
    return all_final_prices

# ---------------------------------------------------------
# Simulate many paths and plot the "fan chart"
# ---------------------------------------------------------
num_simulations = 5000
days = 100
drift = 0.0005
volatility = 0.02
start_price = 100

all_paths = []
for _ in range(num_simulations):
    path = generate_prices(days=days, start_price=start_price, drift=drift, volatility=volatility)
    all_paths.append(path)

plt.figure(figsize=(10, 6))
for path in all_paths:
    plt.plot(path, alpha=0.05, color="steelblue")  # low alpha since 5000 lines overlap heavily
plt.title(f"{num_simulations} Simulated Price Paths ({days} days)")
plt.xlabel("Day")
plt.ylabel("Price")
plt.show()

# ---------------------------------------------------------
# Step 3: Distribution of final prices
# ---------------------------------------------------------
final_prices = [path[-1] for path in all_paths]

average_final = sum(final_prices) / len(final_prices)
best_case = max(final_prices)
worst_case = min(final_prices)

print(f"Starting price: {start_price}")
print(f"Average final price after {days} days: {average_final:.2f}")
print(f"Best case: {best_case:.2f}")
print(f"Worst case: {worst_case:.2f}")

plt.figure(figsize=(10, 5))
plt.hist(final_prices, bins=30, color="steelblue", edgecolor="white")
plt.axvline(start_price, color="black", linestyle="--", label="Starting price")
plt.axvline(average_final, color="red", linestyle="--", label="Average final price")
plt.title("Distribution of Final Prices Across All Simulations")
plt.xlabel("Final Price")
plt.ylabel("Number of Simulations")
plt.legend()
plt.show()

# ---------------------------------------------------------
# Step 4: Probability estimates and confidence range
# ---------------------------------------------------------
target_price = 110

above_target = len([p for p in final_prices if p > target_price])
below_start = len([p for p in final_prices if p < start_price])

prob_above_target = above_target / len(final_prices) * 100
prob_loss = below_start / len(final_prices) * 100

print(f"\nProbability price ends above {target_price}: {prob_above_target:.1f}%")
print(f"Probability price ends below starting price (a loss): {prob_loss:.1f}%")

final_prices_sorted = sorted(final_prices)
p5 = final_prices_sorted[int(0.05 * len(final_prices_sorted))]
p95 = final_prices_sorted[int(0.95 * len(final_prices_sorted))]

print(f"90% confidence range: between {p5:.2f} and {p95:.2f}")
print("(There's a 90% chance, based on this simulation, that the price lands in this range)")

# ---------------------------------------------------------
# Step 5: Compare loss probability & range across volatility levels
# ---------------------------------------------------------
print("\n--- Volatility comparison (drift held constant) ---")
volatilities_to_test = [0.01, 0.02, 0.04]

for vol in volatilities_to_test:
    vol_final_prices = run_monte_carlo(num_simulations=num_simulations, days=days,
                                        drift=drift, volatility=vol, start_price=start_price)

    vol_prob_loss = len([p for p in vol_final_prices if p < start_price]) / len(vol_final_prices) * 100
    vol_sorted = sorted(vol_final_prices)
    vol_p5 = vol_sorted[int(0.05 * len(vol_sorted))]
    vol_p95 = vol_sorted[int(0.95 * len(vol_sorted))]

    print(f"Volatility {vol*100:.0f}% -> loss probability: {vol_prob_loss:.1f}%, "
          f"90% range: [{vol_p5:.2f}, {vol_p95:.2f}]")
