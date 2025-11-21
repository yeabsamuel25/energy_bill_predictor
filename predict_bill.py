import sys
sys.path.append('src')

from src.predictor import BillPredictor

def main():
    print("=== REALISTIC ENERGY BILL PREDICTION ===")
    
    # Initialize predictor with realistic model
    predictor = BillPredictor('models/best_realistic_model.pkl')
    
    if predictor.model is None:
        print("Please train the realistic model first by running: python train_realistic_model.py")
        return
    
    print("\nEnter appliance usage (hours):")
    try:
        ac = float(input("AC usage: "))
        fridge = float(input("Fridge usage: "))
        lights = float(input("Lights usage: "))
        fans = float(input("Fans usage: "))
        washing_machine = float(input("Washing Machine usage: "))
        tv = float(input("TV usage: "))
        
        # Make prediction
        predicted_bill = predictor.predict(ac, fridge, lights, fans, washing_machine, tv)
        
        print(f"\n🎯 PREDICTED ENERGY BILL: ₹{predicted_bill}")
        
        # Show confidence range (approximate)
        confidence_range = predicted_bill * 0.1  # ±10%
        print(f"📊 Expected range: ₹{predicted_bill - confidence_range:.0f} - ₹{predicted_bill + confidence_range:.0f}")
        
    except ValueError:
        print("❌ Please enter valid numbers!")

if __name__ == "__main__":
    main()