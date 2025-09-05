import math
import random
import time

def calculate_mean(data: list[float]) -> float:
    """Step 1: Calculate the average of the list. This must be done first."""
    print(f"⚙️  Step 1: Calculating mean for {len(data):,} numbers...")
    mean = sum(data) / len(data)
    print(f"    -> Mean: {mean:.2f}")
    return mean

def calculate_variance(data: list[float], mean: float) -> float:
    """
    Step 2: Calculate the variance. This requires the mean from Step 1.
    It's the average of the squared differences from the Mean.
    """
    print("⚙️  Step 2: Calculating variance...")
    # This list comprehension is a CPU-intensive operation
    sum_of_squares = sum([(x - mean) ** 2 for x in data])
    variance = sum_of_squares / len(data)
    print(f"    -> Variance: {variance:.2f}")
    return variance

def calculate_std_dev(variance: float) -> float:
    """Step 3: Calculate the standard deviation. This requires the variance from Step 2."""
    print("⚙️  Step 3: Calculating standard deviation...")
    std_dev = math.sqrt(variance)
    print(f"    -> Standard Deviation: {std_dev:.2f}")
    return std_dev

def main():
    """Drives the synchronous calculation process."""
    print("--- Starting Synchronous Standard Deviation Calculation ---")
    start_time = time.time()

    # Generate a very large list to make the computation take time
    # On most modern machines, 50 million floats is a good size
    large_list = [random.random() * 100 for _ in range(50_000_000)]

    # --- THE SYNCHRONOUS PIPELINE ---
    # 1. First, we MUST calculate the mean.
    mean_value = calculate_mean(large_list)

    # 2. Second, we MUST use the mean to find the variance.
    variance_value = calculate_variance(large_list, mean_value)
    
    # 3. Finally, we MUST use the variance to find the standard deviation.
    std_dev_value = calculate_std_dev(variance_value)

    end_time = time.time()
    
    print("\n" + "="*40)
    print(f"📊          Final Result          📊")
    print("="*40)
    print(f"Standard Deviation: {std_dev_value:.4f}")
    print("="*40)
    print(f"\n--- Calculation finished in {end_time - start_time:.2f} seconds ---")


if __name__ == "__main__":
    main()
