import matplotlib.pyplot as plt
from utils.data_filter import get_laptop_features

def price_and_company_plot():
    # 1. Get linked data (Company names and Cleaned Prices)
    # We use 'name' and 'cost' as our dictionary keys
    dataset = get_laptop_features(name="Company", cost="Price")
    
    # 2. Group prices by company for the Boxplot
    company_groups = {}
    for item in dataset:
        c_name = item['name']
        c_price = item['cost']
        
        # Skip entries where price is 0 (the '?' we cleaned earlier) 
        # so they don't ruin our statistics
        if c_price <= 0:
            continue
            
        if c_name not in company_groups:
            company_groups[c_name] = []
        company_groups[c_name].append(c_price)

    # 3. Prepare data for Matplotlib
    sorted_companies = sorted(company_groups.keys())
    data_to_plot = [company_groups[company] for company in sorted_companies]

    # 4. Create the Visualization
    fig, ax = plt.subplots(figsize=(14, 7))
    
    # Create the boxplot
    bplot = ax.boxplot(data_to_plot, 
                       patch_artist=True, 
                       tick_labels=sorted_companies)

    # Styling the plot
    ax.set_title('Laptop Price Distribution per Brand (Cleaned Data)', fontsize=15)
    ax.set_ylabel('Price (Standardized)', fontsize=12)
    ax.set_xlabel('Company', fontsize=12)
    
    # Rotate company names 45 degrees so they are readable
    plt.xticks(rotation=45)
    
    # Color the boxes blue for a professional look
    for patch in bplot['boxes']:
        patch.set_facecolor('lightblue')

    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    price_and_company_plot()