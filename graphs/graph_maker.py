import matplotlib.pyplot as plt
from utils.data_filter import get_laptop_features

def price_and_company_plot():
    dataset = get_laptop_features(name="Company", cost="Price")
    
    # DEBUG 1: Did we get anything from the file?
    print(f"DEBUG: Successfully loaded {len(dataset)} laptops from the filter.")
    if len(dataset) > 0:
        print(f"DEBUG: Example of first laptop: {dataset[0]}")

    company_groups = {}
    for item in dataset:
        c_name = item['name']
        c_price = item['cost']
        
        if c_price is None or c_price <= 0:
            continue
            
        if c_name not in company_groups:
            company_groups[c_name] = []
        company_groups[c_name].append(c_price)

    # DEBUG 2: How many companies actually have valid prices?
    print(f"DEBUG: Found {len(company_groups)} companies with valid price data.")

    if not company_groups:
        print("ERROR: No data found to plot! Check if 'Price' column exists and has numbers.")
        return

    sorted_companies = sorted(company_groups.keys())
    data_to_plot = [company_groups[company] for company in sorted_companies]

    fig, ax = plt.subplots(figsize=(14, 7))
    
    # DEBUG 3: Final check before window opens
    print("DEBUG: Generating plot window...")
    
    bplot = ax.boxplot(data_to_plot, 
                       patch_artist=True, 
                       tick_labels=sorted_companies)

    ax.set_title('Laptop Price Distribution per Brand', fontsize=15)
    ax.set_ylabel('Price', fontsize=12)
    plt.xticks(rotation=45)
    
    for patch in bplot['boxes']:
        patch.set_facecolor('lightblue')

    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    price_and_company_plot()