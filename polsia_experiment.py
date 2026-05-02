"""
Polsia Experiment
-----------------
A simple scientific experiment script for data generation, analysis, and reporting.
"""

import random
import statistics


def run_trial():
    """Run a single trial of the Polsia experiment and return a measurement."""
    # Simulate a measurement drawn from a normal-like distribution via CLT
    return sum(random.gauss(0, 1) for _ in range(10)) / 10


def run_experiment(num_trials=100, seed=None):
    """Run the full experiment and collect measurements."""
    if seed is not None:
        random.seed(seed)
    return [run_trial() for _ in range(num_trials)]


def analyze(measurements):
    """Return basic statistics for a list of measurements."""
    if len(measurements) < 2:
        raise ValueError("At least 2 measurements are required for analysis.")
    return {
        "n": len(measurements),
        "mean": statistics.mean(measurements),
        "stdev": statistics.stdev(measurements),
        "min": min(measurements),
        "max": max(measurements),
    }


def report(results):
    """Print a human-readable summary of the experiment results."""
    print("=== Polsia Experiment Results ===")
    print(f"  Trials : {results['n']}")
    print(f"  Mean   : {results['mean']:.4f}")
    print(f"  Std Dev: {results['stdev']:.4f}")
    print(f"  Min    : {results['min']:.4f}")
    print(f"  Max    : {results['max']:.4f}")


if __name__ == "__main__":
    measurements = run_experiment(num_trials=100, seed=42)
    results = analyze(measurements)
    report(results)
