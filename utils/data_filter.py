from utils.data_extraction import extract_data

def get_laptop_features(**kwargs):
    """
    Extracts, cleans, and filters laptop data.
    Handles '?', 'GB', 'kg', and Indian comma formatting.
    """
    df = extract_data()
    # Convert DataFrame to a list of dictionaries
    full_dataset = df.to_dict('records')
    
    filtered_results = []
    
    for laptop in full_dataset:
        entry = {}
        for key, column_name in kwargs.items():
            value = laptop.get(column_name)

            # 1. Standardize string data (remove commas from Indian formatting)
            if isinstance(value, str):
                value = value.replace(',', '')
            
            # 2. Cleaning Layer with Error Handling (Try/Except)
            
            # Clean RAM (8GB -> 8)
            if column_name == "Ram" and isinstance(value, str):
                try:
                    value = int(value.replace('GB', ''))
                except (ValueError, AttributeError):
                    value = 0 # Fallback for '?'
                
            # Clean Weight (1.3kg -> 1.3)
            elif column_name == "Weight" and isinstance(value, str):
                try:
                    value = float(value.replace('kg', ''))
                except (ValueError, AttributeError):
                    value = 0.0 # Fallback for '?'

            # Clean Price (Currency string -> float)
            elif column_name == "Price":
                try:
                    value = float(value)
                except (ValueError, TypeError):
                    value = 0.0
            
            # Assign the cleaned value to your custom key
            entry[key] = value
            
        filtered_results.append(entry)
        
    return filtered_results

if __name__ == "__main__":
    print(get_laptop_features(name="Company"))