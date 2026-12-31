"""
Tesla Memory Analyzer - A high-performance tool for optimizing in-vehicle memory usage in Tesla vehicles.

This project provides a framework for analyzing and reducing memory footprint in Tesla's vehicle systems.
"""

import sys
from sensor_data import TeslaSensorData
from memory_optimizer import MemoryOptimizer

def main():
    """
    Main entry point for the Tesla Memory Analyzer.

    This function initializes the system and starts the memory analysis process.
    """
    sensor_data = TeslaSensorData()
    optimizer = MemoryOptimizer()

    try:
        while True:
            sensor_data.collect_data()
            optimizer.optimize_memory()
    except KeyboardInterrupt:
        print("Memory analysis stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()
