import sys
sys.path.append('src')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from src.data_loader import DataLoader

def plot_linear_relationships():
    print("=== VISUALIZING LINEAR RELATIONSHIPS ===")
    
    # Load realistic data
    data_loader = DataLoader('data/realistic_energy_bill.csv')
    data = data_loader.load_data()
    
    # Prepare data
    X = data.drop('Bill', axis=1)
    y = data['Bill']
    
    # Fit linear regression
    lr = LinearRegression()
    lr.fit(X, y)
    
    print(f"Linear Regression Coefficients:")
    for feature, coef in zip(X.columns, lr.coef_):
        print(f"  {feature}: {coef:.2f}")
    print(f"Intercept: {lr.intercept_:.2f}")
    
    # Create visualization
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.ravel()
    
    # Plot each feature against Bill with regression line
    features = X.columns
    for i, feature in enumerate(features):
        # Scatter plot
        axes[i].scatter(X[feature], y, alpha=0.3, s=10)
        
        # Regression line
        x_range = np.linspace(X[feature].min(), X[feature].max(), 100)
        feature_index = list(features).index(feature)
        
        # Create dummy data for prediction (all features at mean except current one)
        dummy_X = np.full((100, len(features)), X.mean().values)
        dummy_X[:, feature_index] = x_range
        
        y_pred = lr.predict(dummy_X)
        axes[i].plot(x_range, y_pred, 'r-', linewidth=2)
        
        # Formatting
        axes[i].set_xlabel(f'{feature} (hours)')
        axes[i].set_ylabel('Bill (₹)')
        axes[i].set_title(f'{feature} vs Bill\nCoefficient: {lr.coef_[feature_index]:.2f}')
        axes[i].grid(True, alpha=0.3)
    
    # Remove empty subplot
    fig.delaxes(axes[5])
    
    plt.tight_layout()
    plt.suptitle('Linear Relationships: Appliance Usage vs Energy Bill', fontsize=16, y=1.02)
    plt.show()

def plot_correlation_heatmap_detailed():
    print("\n=== DETAILED CORRELATION HEATMAP ===")
    
    # Load data
    data_loader = DataLoader('data/realistic_energy_bill.csv')
    data = data_loader.load_data()
    
    # Calculate correlation matrix
    correlation = data.corr()
    
    # Create heatmap
    plt.figure(figsize=(10, 8))
    mask = np.triu(np.ones_like(correlation, dtype=bool))  # Mask upper triangle
    
    sns.heatmap(correlation, 
                mask=mask,
                annot=True, 
                cmap='RdBu_r', 
                center=0,
                square=True,
                fmt='.3f',
                cbar_kws={'shrink': 0.8})
    
    plt.title('Feature Correlation Heatmap\n(Realistic Energy Data)', fontsize=16, pad=20)
    plt.tight_layout()
    plt.show()

def plot_actual_vs_predicted():
    print("\n=== ACTUAL VS PREDICTED VALUES ===")
    
    # Load data and prepare
    data_loader = DataLoader('data/realistic_energy_bill.csv')
    X_train, X_test, y_train, y_test = data_loader.prepare_data()
    
    # Train linear regression
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    
    # Predictions
    y_pred = lr.predict(X_test)
    
    # Create scatter plot
    plt.figure(figsize=(10, 8))
    
    plt.scatter(y_test, y_pred, alpha=0.5, s=20)
    
    # Perfect prediction line
    min_val = min(y_test.min(), y_pred.min())
    max_val = max(y_test.max(), y_pred.max())
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2, label='Perfect Prediction')
    
    plt.xlabel('Actual Bill (₹)')
    plt.ylabel('Predicted Bill (₹)')
    plt.title('Actual vs Predicted Energy Bills\n(Linear Regression)', fontsize=16)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Add R² score to plot
    r2 = lr.score(X_test, y_test)
    plt.text(0.05, 0.95, f'R² = {r2:.3f}', transform=plt.gca().transAxes, 
             fontsize=12, verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    plt.tight_layout()
    plt.show()

def plot_feature_importance():
    print("\n=== FEATURE IMPORTANCE ===")
    
    # Load data
    data_loader = DataLoader('data/realistic_energy_bill.csv')
    data = data_loader.load_data()
    
    # Calculate correlation with target
    correlation_with_bill = data.corr()['Bill'].drop('Bill').sort_values(ascending=True)
    
    # Create horizontal bar plot
    plt.figure(figsize=(10, 6))
    
    colors = plt.cm.viridis(np.linspace(0, 1, len(correlation_with_bill)))
    bars = plt.barh(range(len(correlation_with_bill)), correlation_with_bill.values, color=colors)
    
    plt.yticks(range(len(correlation_with_bill)), correlation_with_bill.index)
    plt.xlabel('Correlation with Bill')
    plt.title('Feature Importance: Correlation with Energy Bill', fontsize=16)
    plt.grid(True, alpha=0.3, axis='x')
    
    # Add value labels on bars
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width + 0.01, bar.get_y() + bar.get_height()/2, 
                f'{width:.3f}', ha='left', va='center', fontweight='bold')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Run all visualizations
    plot_linear_relationships()
    plot_correlation_heatmap_detailed()
    plot_actual_vs_predicted()
    plot_feature_importance()
    
    print("\n✅ All visualizations completed!")