import pandas as pd
import numpy as np
import os

def analyze_and_clean_data():
    print("=== SMART DATA CLEANING ANALYSIS ===")
    
    # Load original data
    data = pd.read_csv('data/10k_cleaned_hourly_usage_with_bill.csv')
    
    print(f"Original data shape: {data.shape}")
    print(f"Duplicate rows: {data.duplicated().sum()}")
    
    # Analyze duplicates
    duplicate_groups = data[data.duplicated(keep=False)].groupby(list(data.columns)).size().reset_index(name='count')
    duplicate_groups = duplicate_groups[duplicate_groups['count'] > 1]
    
    print(f"\nDuplicate patterns found: {len(duplicate_groups)}")
    print("Top duplicate patterns:")
    print(duplicate_groups.sort_values('count', ascending=False).head(10))
    
    # Option 1: Keep all duplicates (realistic - common patterns exist)
    data_keep_duplicates = data.copy()
    print(f"\nOption 1 - Keep all duplicates: {data_keep_duplicates.shape}")
    
    # Option 2: Remove exact duplicates
    data_no_duplicates = data.drop_duplicates()
    print(f"Option 2 - Remove exact duplicates: {data_no_duplicates.shape}")
    
    # Option 3: Add small noise to duplicates to make them unique
    data_smart_clean = data.copy()
    duplicates_mask = data_smart_clean.duplicated(keep=False)
    
    if duplicates_mask.any():
        # Add tiny random noise only to duplicate rows
        np.random.seed(42)
        noise = np.random.normal(0, 0.01, duplicates_mask.sum())
        data_smart_clean.loc[duplicates_mask, 'Bill'] = data_smart_clean.loc[duplicates_mask, 'Bill'] * (1 + noise)
    
    print(f"Option 3 - Smart clean (add noise to duplicates): {data_smart_clean.shape}")
    print(f"Duplicates after smart cleaning: {data_smart_clean.duplicated().sum()}")
    
    # Compare statistics
    print("\n=== DATA COMPARISON ===")
    print("Original data - Bill stats:")
    print(f"  Mean: {data['Bill'].mean():.2f}, Std: {data['Bill'].std():.2f}")
    
    print("No duplicates - Bill stats:")
    print(f"  Mean: {data_no_duplicates['Bill'].mean():.2f}, Std: {data_no_duplicates['Bill'].std():.2f}")
    
    print("Smart clean - Bill stats:")
    print(f"  Mean: {data_smart_clean['Bill'].mean():.2f}, Std: {data_smart_clean['Bill'].std():.2f}")
    
    # Save cleaned versions
    data_no_duplicates.to_csv('data/energy_bill_no_duplicates.csv', index=False)
    data_smart_clean.to_csv('data/energy_bill_smart_clean.csv', index=False)
    
    print(f"\n✅ Cleaned datasets saved:")
    print(f"   - energy_bill_no_duplicates.csv ({data_no_duplicates.shape[0]} rows)")
    print(f"   - energy_bill_smart_clean.csv ({data_smart_clean.shape[0]} rows)")
    
    return data, data_no_duplicates, data_smart_clean

def test_model_performance():
    """Test how cleaning affects model performance"""
    print("\n=== MODEL PERFORMANCE COMPARISON ===")
    
    from src.data_loader import DataLoader
    from src.model_trainer import ModelTrainer
    
    datasets = {
        'Original': 'data/10k_cleaned_hourly_usage_with_bill.csv',
        'No Duplicates': 'data/energy_bill_no_duplicates.csv', 
        'Smart Clean': 'data/energy_bill_smart_clean.csv'
    }
    
    results = {}
    
    for name, file_path in datasets.items():
        if os.path.exists(file_path):
            print(f"\nTesting {name}...")
            loader = DataLoader(file_path)
            X_train, X_test, y_train, y_test = loader.prepare_data()
            
            trainer = ModelTrainer()
            model_results, best_model = trainer.train_models(X_train, X_test, y_train, y_test)
            
            results[name] = {
                'dataset_size': len(loader.data),
                'best_model': trainer.best_model_name,
                'best_rmse': trainer.best_score,
                'best_r2': model_results[trainer.best_model_name]['R2']
            }
    
    # Print comparison
    print("\n" + "="*50)
    print("PERFORMANCE COMPARISON:")
    print("="*50)
    for name, result in results.items():
        print(f"{name}:")
        print(f"  Dataset size: {result['dataset_size']}")
        print(f"  Best model: {result['best_model']}")
        print(f"  RMSE: {result['best_rmse']:.2f}")
        print(f"  R²: {result['best_r2']:.4f}")
        print()

if __name__ == "__main__":
    # Analyze and clean data
    original, no_dup, smart_clean = analyze_and_clean_data()
    
    # Test model performance on different versions
    test_model_performance()