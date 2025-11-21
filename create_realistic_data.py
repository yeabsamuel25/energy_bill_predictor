import pandas as pd
import numpy as np
import os

def create_realistic_dataset():
    print("=== CREATING REALISTIC ENERGY DATASET ===")
    
    # Load original data
    data = pd.read_csv('data/10k_cleaned_hourly_usage_with_bill.csv')
    
    print("Original data statistics:")
    print(f"Bill - Mean: {data['Bill'].mean():.2f}, Std: {data['Bill'].std():.2f}")
    
    # Add realistic variations:
    # 1. Add random noise (5% variation)
    np.random.seed(42)
    noise_percentage = np.random.normal(0, 0.08, len(data))  # 8% noise
    data['Bill'] = data['Bill'] * (1 + noise_percentage)
    
    # 2. Add some random variations to fridge usage (since it was constant 24)
    data['fridge'] = 24 + np.random.randint(-2, 3, len(data))  # 22-26 hours
    
    # 3. Round to whole numbers (like real billing)
    data['Bill'] = data['Bill'].round().astype(int)
    
    # 4. Ensure no negative bills
    data['Bill'] = data['Bill'].clip(lower=800)
    
    print("\nRealistic data statistics:")
    print(f"Bill - Mean: {data['Bill'].mean():.2f}, Std: {data['Bill'].std():.2f}")
    print(f"Fridge usage range: {data['fridge'].min()} - {data['fridge'].max()} hours")
    
    # Save new dataset
    data.to_csv('data/realistic_energy_bill.csv', index=False)
    print(f"\n✅ Realistic dataset saved: data/realistic_energy_bill.csv")
    print(f"Shape: {data.shape}")
    
    # Show sample of new data
    print("\nSample of realistic data:")
    print(data.head(10))
    
    return data

if __name__ == "__main__":
    create_realistic_dataset()