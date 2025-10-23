# E-commerce Data Analysis

This project provides a comprehensive analysis of e-commerce sales data, featuring both an interactive Streamlit dashboard and a detailed Jupyter notebook analysis.

## Project Structure

```
data-analysis-ecommerce/
├── ecommerce_data/              # Raw data directory
│   ├── orders_dataset.csv
│   ├── order_items_dataset.csv
│   ├── products_dataset.csv
│   ├── customers_dataset.csv
│   └── order_reviews_dataset.csv
├── data_loader.py               # Data loading and processing module
├── business_metrics.py          # Business metrics calculation module
├── dashboard.py                 # Interactive Streamlit dashboard (recommended)
├── EDA.ipynb                    # Original exploratory analysis notebook
├── EDA_Refactored.ipynb         # Refactored analysis notebook
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Features

### Interactive Dashboard (dashboard.py)

A professional Streamlit dashboard with:

- **Dynamic Date Range Filtering**: Select any date range to analyze
- **KPI Cards**: Key metrics with trend indicators
  - Total Revenue
  - Monthly Growth Rate
  - Average Order Value
  - Total Orders
- **Interactive Visualizations**:
  - Monthly revenue trend (current vs previous period)
  - Top 10 product categories
  - Revenue by state (US choropleth map)
  - Customer satisfaction by delivery speed
- **Bottom Metrics**: Average delivery time and review score with stars
- **Automatic Period Comparison**: Compares with equivalent previous period

### Refactored Analysis (EDA_Refactored.ipynb)

The refactored notebook provides:

- **Configurable Analysis**: Easily analyze any date range by changing configuration parameters
- **Modular Code**: Reusable functions in separate modules for maintainability
- **Comprehensive Documentation**: Clear explanations of business metrics and data dictionary
- **Enhanced Visualizations**: Professional charts with proper titles, labels, and color schemes
- **Period Comparison**: Compare current period performance against previous periods
- **Multiple Analysis Dimensions**:
  - Revenue analysis (total revenue, growth rate, trends)
  - Product category performance
  - Geographic analysis by state
  - Customer experience metrics (reviews, delivery times)

### Custom Modules

**data_loader.py**
- `EcommerceDataLoader`: Class for loading and processing e-commerce datasets
- Functions for data preparation, filtering, and transformation
- Handles datetime conversions and data merging

**business_metrics.py**
- `BusinessMetrics`: Class with static methods for calculating business metrics
- Revenue calculations (total, growth, average order value)
- Customer experience metrics (reviews, delivery performance)
- Period comparison utilities

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
python3 -m pip install -r requirements.txt --user
```

## Usage

### Running the Interactive Dashboard (Recommended)

1. Launch the Streamlit dashboard:
```bash
python3 -m streamlit run dashboard.py
```

2. The dashboard will open in your browser at `http://localhost:8501`

3. Use the date range filter in the top-right to select your analysis period

4. All charts and metrics will update automatically based on your selection

#### Dashboard Layout

**Header Section**
- Title on the left, date range filter on the right
- Date filter applies globally to all metrics and charts

**KPI Cards Row**
Four key metrics displayed with trend indicators:
- Total Revenue (with growth %)
- Monthly Growth Rate
- Average Order Value (with growth %)
- Total Orders (with growth %)
- Green arrows indicate positive trends, red arrows indicate negative trends

**Charts Grid (2x2)**
- Monthly Revenue Trend: Line chart comparing current period (solid line) vs previous period (dashed line)
- Top 10 Product Categories: Horizontal bar chart with blue gradient, sorted by revenue
- Revenue by State: Interactive US choropleth map with blue gradient
- Customer Satisfaction vs Delivery Speed: Bar chart showing review scores by delivery time buckets (1-3 days, 4-7 days, 8+ days)

**Bottom Cards**
- Average Delivery Time: Shows average days with trend indicator
- Average Review Score: Shows score out of 5 with star visualization

#### Using the Dashboard

**Filtering Data:**
1. Click the date range picker in the top-right corner
2. Select your desired start and end dates
3. All metrics, KPIs, and charts update automatically
4. The dashboard compares your selected period with an equivalent previous period of the same length

**Understanding Trends:**
- Trend arrows and percentages show change vs comparison period
- For Revenue, AOV, Orders: Green up arrow = growth (good), Red down arrow = decline (bad)
- For Delivery Time: Green down arrow = faster (good), Red up arrow = slower (bad)

**Interactive Features:**
- Hover over any chart for detailed values
- Use chart toolbars to zoom, pan, or download images
- Click and drag on maps to explore different regions
- All values are formatted for readability (e.g., $300K instead of $300,000)

**Common Use Cases:**
- Monthly Business Review: Set date range to last month and review all KPIs
- Quarterly Analysis: Select Q1, Q2, Q3, or Q4 to analyze seasonal trends
- Year-over-Year: Select full year to compare with previous year automatically
- Custom Periods: Select any date range for ad-hoc analysis

### Running the Refactored Analysis

1. Open the refactored notebook:
```bash
export PATH="/Users/$USER/Library/Python/3.9/bin:$PATH"
jupyter notebook EDA_Refactored.ipynb
```

2. Configure the analysis period in the Configuration section:
```python
# Analysis Configuration
CURRENT_YEAR = 2023
CURRENT_MONTH = None  # Set to None for entire year, or 1-12 for specific month
COMPARISON_YEAR = 2022
COMPARISON_MONTH = None
```

3. Run all cells to generate the complete analysis

### Customizing the Analysis

#### Analyze a Specific Month
```python
CURRENT_YEAR = 2023
CURRENT_MONTH = 6  # June 2023
COMPARISON_YEAR = 2023
COMPARISON_MONTH = 5  # Compare to May 2023
```

#### Analyze a Custom Date Range
```python
CURRENT_START_DATE = '2023-01-01'
CURRENT_END_DATE = '2023-03-31'  # Q1 2023
COMPARISON_START_DATE = '2022-01-01'
COMPARISON_END_DATE = '2022-03-31'  # Q1 2022
```

### Using the Custom Modules

#### Loading Data
```python
from data_loader import EcommerceDataLoader

# Initialize loader
loader = EcommerceDataLoader(data_dir='ecommerce_data')

# Load all datasets
datasets = loader.load_all_datasets()

# Prepare data for analysis
orders_prep = loader.prepare_orders_data()
sales_data = loader.create_sales_dataset(orders_prep)

# Filter by date range
sales_2023 = loader.filter_by_date_range(sales_data, year=2023)
```

#### Calculating Metrics
```python
from business_metrics import BusinessMetrics

metrics = BusinessMetrics()

# Calculate revenue metrics
total_revenue = metrics.calculate_total_revenue(sales_data)
avg_order_value = metrics.calculate_average_order_value(sales_data)

# Compare periods
comparison = metrics.compare_periods(sales_current, sales_previous)

# Calculate category performance
category_revenue = metrics.calculate_category_revenue(sales_data)
```

## Key Metrics Calculated

### Revenue Metrics
- Total Revenue
- Revenue Growth Rate (YoY, MoM)
- Average Order Value (AOV)
- Total Number of Orders

### Product Metrics
- Revenue by Product Category
- Top Performing Categories

### Geographic Metrics
- Revenue by State
- Geographic Revenue Distribution

### Customer Experience Metrics
- Average Review Score
- Review Score Distribution
- Average Delivery Time
- Delivery Speed Impact on Satisfaction
- Order Status Distribution

## Data Dictionary

### Orders Dataset
- `order_id`: Unique order identifier
- `customer_id`: Unique customer identifier
- `order_status`: Order status (delivered, canceled, pending, etc.)
- `order_purchase_timestamp`: Order placement date/time
- `order_delivered_customer_date`: Delivery date/time

### Order Items Dataset
- `order_id`: Reference to order
- `product_id`: Reference to product
- `price`: Item price
- `freight_value`: Shipping cost

### Products Dataset
- `product_id`: Unique product identifier
- `product_category_name`: Product category

### Customers Dataset
- `customer_id`: Unique customer identifier
- `customer_state`: Customer state (2-letter code)
- `customer_city`: Customer city

### Reviews Dataset
- `review_id`: Unique review identifier
- `order_id`: Reference to order
- `review_score`: Rating (1-5 scale)

## Outputs

The analysis generates:

1. **Summary Statistics**: Printed metrics for key performance indicators
2. **Comparison Reports**: Period-over-period comparison tables
3. **Visualizations**:
   - Monthly revenue trend line chart
   - Product category revenue bar chart
   - Geographic revenue choropleth map
   - Review score distribution chart

## Best Practices

1. **Always review the configuration** before running the analysis
2. **Check data availability** for your selected date range
3. **Validate results** against known business metrics
4. **Document assumptions** when interpreting results
5. **Save outputs** by exporting visualizations or results as needed

## Troubleshooting

### Dashboard Issues

**Dashboard won't load:**
- Ensure all dependencies are installed: `python3 -m pip install -r requirements.txt --user`
- Verify data files exist in `ecommerce_data/` directory
- Check terminal for error messages

**Charts not updating after date change:**
- Wait a few seconds for data recalculation
- Refresh browser page if needed
- Ensure selected date range contains data

**Empty or missing data:**
- Verify the selected date range has records in your datasets
- Try expanding the date range
- Check that all CSV files are properly formatted

**Slow performance:**
- Use shorter date ranges for faster loading
- Clear browser cache and refresh
- Data is cached after first load for better performance

### Notebook Issues

**ModuleNotFoundError for data_loader or business_metrics:**
- Ensure you're running from the project directory
- Verify module files exist in the same directory

**FileNotFoundError for CSV files:**
- Check that `ecommerce_data` directory exists
- Verify all required CSV files are present

**Empty results for a specific period:**
- Confirm data exists for your configured date range
- Check date format in configuration

**SettingWithCopyWarning:**
- Resolved in refactored version using `.copy()` methods

## Future Enhancements

Potential extensions to this analysis:

1. Customer segmentation analysis (RFM analysis)
2. Cohort analysis for customer retention
3. Predictive modeling for demand forecasting
4. Time series forecasting for revenue
5. Customer lifetime value calculations
6. Product recommendation analysis
7. Inventory optimization insights

## Contributing

To extend or modify this analysis:

1. Add new metric functions to `business_metrics.py`
2. Add new data processing functions to `data_loader.py`
3. Create new analysis sections in the notebook
4. Update documentation for any new features

## License

This project is for educational and analytical purposes.
