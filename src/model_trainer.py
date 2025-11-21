import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

class ModelTrainer:
    def __init__(self):
        self.models = {
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'Linear Regression': LinearRegression(),
            'Ridge Regression': Ridge(alpha=1.0),
            'SVR': SVR(kernel='rbf')
        }
        self.best_model = None
        self.best_score = float('inf')
        self.best_model_name = None
    
    def evaluate_model(self, y_true, y_pred, model_name):
        """Evaluate model performance"""
        mae = mean_absolute_error(y_true, y_pred)
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_true, y_pred)
        
        print(f"\n{model_name} Performance:")
        print(f"MAE: {mae:.2f}")
        print(f"MSE: {mse:.2f}")
        print(f"RMSE: {rmse:.2f}")
        print(f"R² Score: {r2:.4f}")
        
        return {'MAE': mae, 'MSE': mse, 'RMSE': rmse, 'R2': r2}
    
    def train_models(self, X_train, X_test, y_train, y_test):
        """Train all models and evaluate performance"""
        results = {}
        
        for name, model in self.models.items():
            print(f"\n=== Training {name} ===")
            
            # Train model
            model.fit(X_train, y_train)
            
            # Predictions
            y_pred = model.predict(X_test)
            
            # Evaluate
            results[name] = self.evaluate_model(y_test, y_pred, name)
            
            # Check if this is the best model
            if results[name]['RMSE'] < self.best_score:
                self.best_score = results[name]['RMSE']
                self.best_model = model
                self.best_model_name = name
        
        print(f"\n🎯 BEST MODEL: {self.best_model_name} (RMSE: {self.best_score:.2f})")
        return results, self.best_model
    
    def save_best_model(self, model_path='models/best_model.pkl'):
        """Save the best model"""
        if self.best_model is not None:
            # Create models directory if it doesn't exist
            os.makedirs(os.path.dirname(model_path), exist_ok=True)
            
            # Save model
            joblib.dump(self.best_model, model_path)
            print(f"✅ Best model saved as {model_path}")
        else:
            print("❌ No model trained yet!")