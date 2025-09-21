# erosion_model.py
import os

def calculate_erosion(data):
    # Placeholder for erosion calculation logic
    print("Calculating erosion...")
    return data * 0.5

def main():
    # This is a dummy API key for demonstration purposes
    API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" # Line 15 - Hardcoded API Key
    
    # Simulate some data
    river_data = [10, 12, 15, 13, 11]
    eroded_data = calculate_erosion(river_data)
    print(f"Eroded data: {eroded_data}")

if __name__ == "__main__":
    main()