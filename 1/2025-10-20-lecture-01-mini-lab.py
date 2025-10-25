import numpy as np

# --- Configuration for the Lab ---
SAMPLE_SIZE = 1000
EXPONENTIAL_RATE = 0.5  # Mean of the Exponential distribution will be 1/0.5 = 2.0
PARETO_ALPHA = (
    1.5  # Shape parameter for heavy-tail (requires 1 < alpha < 2 for infinite variance)
)
PARETO_MIN = 1.0  # Scale parameter (minimum value)
THRESHOLD = 10  # The value used to define the 'extreme tail'

# --- 1. Generate Datasets ---

# Dataset A: Exponential Distribution (Traditional Traffic Model)
# Use np.random.default_rng() for modern, recommended random number generation
rng = np.random.default_rng(42)  # Seed for reproducibility

# A: Exponential Data (loc=0, scale=1/rate). Scale is 1/0.5 = 2.0
data_a = rng.exponential(scale=1.0 / EXPONENTIAL_RATE, size=SAMPLE_SIZE)

# Dataset B: Pareto Distribution (Heavy-Tailed / Modern Traffic Model)
# Pareto CDF: F(x) = 1 - (x_m / x)^alpha
# Inverse CDF (for sampling): x = x_m * (1 - U)^(-1/alpha)
# numpy.random.pareto samples are generated with: (1 - U)^(-1/alpha) - 1, so we adjust.
# Using the form from: x = x_m * (rng.uniform(size=SAMPLE_SIZE))**(-1.0 / PARETO_ALPHA)
data_b = PARETO_MIN * (rng.uniform(size=SAMPLE_SIZE)) ** (-1.0 / PARETO_ALPHA)

print("--- Mini Lab ---")
print(f"Sample Size: {SAMPLE_SIZE} data points in each set.")
print("-" * 40)

# --- 2. Lab Tasks & Analysis ---

print("## Dataset A: Exponential (Traditional Traffic)")

# Task 1: Mean and Max

# Task 2: Analyze the Top N%
print("-" * 40)


print("## Dataset B: Pareto (Heavy-Tailed / Modern Traffic)")

# Task 1: Mean and Max

# Task 2: Analyze the Top N%
print("-" * 40)
