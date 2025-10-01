# Import Required Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def analyze_sales_data(
        file_path='sales_data.csv',
        product_col='Item Type',
        region_col='Region',
        date_col='Order Date',
        sales_col='Total Revenue'
):
    # Load the CSV File
    df = pd.read_csv(file_path)
    print("Dataset loaded successfully!\n")

    # Show first 5 rows
    print("First 5 rows of data:")
    print(df.head(), "\n")

    # Explore the Dataset
    print("Dataset info:")
    df.info()
    print("\nSummary statistics:")
    print(df.describe())
    print("\nColumns:")
    print(df.columns.tolist())

    # Check for missing data
    print("\nMissing values in each column:")
    print(df.isnull().sum())

    # Create 'Sales' column if not present
    if 'Sales' not in df.columns:
        print(f"\n'Sales' column not found. Using '{sales_col}' as Sales.")
        df['Sales'] = df[sales_col]

    # Convert date column to datetime
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    if df[date_col].isnull().any():
        print(f"Warning: Some dates in '{date_col}' could not be parsed and will be set as NaT.")

    # Basic Analysis Using groupby() and sum()

    # Total Sales by Product
    product_sales = df.groupby(product_col)['Sales'].sum().sort_values(ascending=False)
    print(f"\nTotal Sales by {product_col}:")
    print(product_sales)

    # Total Sales by Region
    region_sales = df.groupby(region_col)['Sales'].sum()
    print(f"\nTotal Sales by {region_col}:")
    print(region_sales)

    # Sales Over Time (Monthly)
    monthly_sales = df.groupby(df[date_col].dt.to_period('M'))['Sales'].sum()
    print("\nMonthly Sales:")
    print(monthly_sales)

    # Plotting the Results
    sns.set_style('whitegrid')

    # Product Sales Bar Chart
    plt.figure(figsize=(10, 5))
    product_sales.plot(kind='bar', title=f'Sales by {product_col}')
    plt.ylabel('Total Sales')
    plt.xlabel(product_col)
    plt.tight_layout()
    plt.show()

    # Region Sales Pie Chart
    plt.figure(figsize=(8, 8))
    region_sales.plot(kind='pie', autopct='%1.1f%%', startangle=140, title=f'Sales by {region_col}')
    plt.ylabel('')
    plt.tight_layout()
    plt.show()

    # Monthly Sales Trend
    plt.figure(figsize=(12, 6))
    monthly_sales.plot(kind='line', marker='o', title='Monthly Sales Trend')
    plt.ylabel('Sales')
    plt.xlabel('Month')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # Top Selling Products (Top 5)
    top_products = product_sales.nlargest(5)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=top_products.values, y=top_products.index, palette='viridis')
    plt.title('Top 5 Selling Products')
    plt.xlabel('Sales')
    plt.ylabel(product_col)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # You can change the file path or columns here if needed
    analyze_sales_data(file_path='sales_data.csv')
