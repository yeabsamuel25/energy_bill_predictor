import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None
        self.X = None
        self.y = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.scaler = StandardScaler()
    
    def load_data(self):
        """Load and basic exploration of the dataset"""
        self.data = pd.read_csv(self.file_path)
        print("Dataset loaded successfully!")
        print(f"Shape: {self.data.shape}")
        print("\nFirst 5 rows:")
        print(self.data.head())
        print("\nDataset Info:")
        print(self.data.info())
        print("\nBasic Statistics:")
        print(self.data.describe())
        return self.data
    
    def explore_data(self):
        """Explore data characteristics"""
        if self.data is None:
            self.load_data()
        
        print("\n=== DATA EXPLORATION ===")
        print(f"Missing values:\n{self.data.isnull().sum()}")
        print(f"\nDuplicate rows: {self.data.duplicated().sum()}")
        
        # Check correlation with target
        correlation = self.data.corr()['Bill'].sort_values(ascending=False)
        print(f"\nCorrelation with Bill:\n{correlation}")
        
        return correlation
    
    def prepare_data(self, test_size=0.2, random_state=42):
        """Prepare data for training"""
        if self.data is None:
            self.load_data()
        
        # Separate features and target
        self.X = self.data.drop('Bill', axis=1)
        self.y = self.data['Bill']
        
        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=test_size, random_state=random_state
        )
        
        # Scale the features
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)
        
        print(f"\nTraining set: {self.X_train_scaled.shape}")
        print(f"Test set: {self.X_test_scaled.shape}")
        
        return self.X_train_scaled, self.X_test_scaled, self.y_train, self.y_test