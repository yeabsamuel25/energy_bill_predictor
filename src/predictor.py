import joblib
import numpy as np
import pandas as pd

class BillPredictor:
    def __init__(self, model_path='models/best_model.pkl'):
        self.model = None
        self.model_path = model_path
        self.load_model()
    
    def load_model(self):
        """Load the trained model"""
        try:
            self.model = joblib.load(self.model_path)
            print("✅ Model loaded successfully!")
        except FileNotFoundError:
            print("❌ Model file not found. Please train the model first.")
            self.model = None
    
    def predict(self, ac, fridge, lights, fans, washing_machine, tv):
        """Predict bill for given appliance usage"""
        if self.model is None:
            return "Model not loaded. Please train the model first."
        
        # Create input array
        input_data = np.array([[ac, fridge, lights, fans, washing_machine, tv]])
        
        # Make prediction
        prediction = self.model.predict(input_data)
        
        return round(prediction[0], 2)
    
    def predict_batch(self, input_data):
        """Predict bills for multiple inputs"""
        if self.model is None:
            return "Model not loaded. Please train the model first."
        
        predictions = self.model.predict(input_data)
        return predictions