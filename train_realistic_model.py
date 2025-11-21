import sys
sys.path.append('src')

from src.data_loader import DataLoader
from src.model_trainer import ModelTrainer
from src.utils import plot_correlation_heatmap, plot_feature_importance

def main():
    print("=== REALISTIC ENERGY BILL PREDICTION MODEL TRAINING ===")
    
    # Initialize data loader with realistic data
    data_loader = DataLoader('data/realistic_energy_bill.csv')
    
    # Load and explore data
    data = data_loader.load_data()
    correlation = data_loader.explore_data()
    
    # Plot correlation heatmap
    plot_correlation_heatmap(data)
    
    # Prepare data for training
    X_train, X_test, y_train, y_test = data_loader.prepare_data()
    
    # Initialize and train models
    trainer = ModelTrainer()
    results, best_model = trainer.train_models(X_train, X_test, y_train, y_test)
    
    # Save the best model with realistic prefix
    trainer.save_best_model('models/best_realistic_model.pkl')
    
    # Plot feature importance for the best model
    if hasattr(best_model, 'feature_importances_'):
        feature_names = data.drop('Bill', axis=1).columns
        plot_feature_importance(best_model, feature_names)
    
    print("\n✅ Realistic model training completed!")
    print("Use 'python predict_realistic_bill.py' to make predictions")

if __name__ == "__main__":
    main()