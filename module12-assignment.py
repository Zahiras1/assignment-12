# Module 12 Assignment: Business Analytics Fundamentals and Applications
# GreenGrocer Data Analysis

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Welcome message
print("=" * 60)
print("GREENGROCER BUSINESS ANALYTICS")
print("=" * 60)

# ----- USE THE FOLLOWING CODE TO CREATE SAMPLE DATA (DO NOT MODIFY) -----
np.random.seed(42)

stores = ["Tampa", "Orlando", "Miami", "Jacksonville", "Gainesville"]
store_data = {
    "Store": stores,
    "SquareFootage": [15000, 12000, 18000, 10000, 8000],
    "StaffCount": [45, 35, 55, 30, 25],
    "YearsOpen": [5, 3, 7, 2, 1],
    "WeeklyMarketingSpend": [2500, 2000, 3000, 1800, 1500]
}
store_df = pd.DataFrame(store_data)

departments = ["Produce", "Dairy", "Bakery", "Grocery", "Prepared Foods"]
categories = {
    "Produce": ["Organic Vegetables", "Organic Fruits", "Fresh Herbs"],
    "Dairy": ["Milk & Cream", "Cheese", "Yogurt"],
    "Bakery": ["Bread", "Pastries", "Cakes"],
    "Grocery": ["Grains", "Canned Goods", "Snacks"],
    "Prepared Foods": ["Hot Bar", "Salad Bar", "Sandwiches"]
}

sales_data = []
dates = pd.date_range(start="2023-01-01", end="2023-12-31", freq="D")

store_performance = {
    "Tampa": 1.0, "Orlando": 0.85, "Miami": 1.2,
    "Jacksonville": 0.75, "Gainesville": 0.65
}

dept_performance = {
    "Produce": 1.2, "Dairy": 1.0, "Bakery": 0.85,
    "Grocery": 0.95, "Prepared Foods": 1.1
}

for date in dates:
    month = date.month
    seasonal_factor = 1.0
    if month in [6, 7, 8]:
        seasonal_factor = 1.15
    elif month == 12:
        seasonal_factor = 1.25
    elif month in [1, 2]:
        seasonal_factor = 0.9

    dow_factor = 1.3 if date.dayofweek >= 5 else 1.0

    for store in stores:
        for dept in departments:
            for category in categories[dept]:
                base_sales = np.random.normal(loc=500, scale=100)
                sales_amount = base_sales * store_performance[store] * dept_performance[dept] * seasonal_factor * dow_factor
                sales_amount *= np.random.normal(loc=1.0, scale=0.1)

                base_margin = {
                    "Produce": 0.25, "Dairy": 0.22, "Bakery": 0.35,
                    "Grocery": 0.20, "Prepared Foods": 0.40
                }[dept]

                profit_margin = base_margin * np.random.normal(loc=1.0, scale=0.05)
                profit_margin = max(min(profit_margin, 0.5), 0.15)

                profit = sales_amount * profit_margin

                sales_data.append({
                    "Date": date,
                    "Store": store,
                    "Department": dept,
                    "Category": category,
                    "Sales": round(sales_amount, 2),
                    "ProfitMargin": round(profit_margin, 4),
                    "Profit": round(profit, 2)
                })

sales_df = pd.DataFrame(sales_data)

customer_data = []
total_customers = 5000
segments = ["Health Enthusiast", "Gourmet Cook", "Family Shopper", "Budget Organic", "Occasional Visitor"]
segment_probabilities = [0.25, 0.20, 0.30, 0.15, 0.10]

store_probs = {"Tampa": 0.25, "Orlando": 0.20, "Miami": 0.30, "Jacksonville": 0.15, "Gainesville": 0.10}

for i in range(total_customers):
    segment = np.random.choice(segments, p=segment_probabilities)
    preferred_store = np.random.choice(stores, p=list(store_probs.values()))
    visit_frequency = np.random.randint(1, 15)
    avg_basket = np.random.normal(loc=100, scale=30)

    customer_data.append({
        "CustomerID": f"C{i+1:04d}",
        "Segment": segment,
        "PreferredStore": preferred_store,
        "VisitsPerMonth": visit_frequency,
        "AvgBasketSize": round(avg_basket, 2),
        "MonthlySpend": round(visit_frequency * avg_basket, 2)
    })

customer_df = pd.DataFrame(customer_data)

operational_data = []
for store in stores:
    store_sales = sales_df[sales_df["Store"] == store]["Sales"].sum()
    store_profit = sales_df[sales_df["Store"] == store]["Profit"].sum()

    operational_data.append({
        "Store": store,
        "AnnualSales": round(store_sales, 2),
        "AnnualProfit": round(store_profit, 2),
        "SalesPerSqFt": round(store_sales / 10000, 2),
        "SalesPerStaff": round(store_sales / 30, 2)
    })

operational_df = pd.DataFrame(operational_data)

# ---------------- FUNCTIONS ----------------

def analyze_sales_performance():
    return {
        'total_sales': float(sales_df["Sales"].sum()),
        'total_profit': float(sales_df["Profit"].sum()),
        'avg_profit_margin': float(sales_df["ProfitMargin"].mean()),
        'sales_by_store': sales_df.groupby("Store")["Sales"].sum(),
        'sales_by_dept': sales_df.groupby("Department")["Sales"].sum()
    }

def visualize_sales_distribution():
    store_fig = plt.figure()
    sales_df.groupby("Store")["Sales"].sum().plot(kind="bar")

    dept_fig = plt.figure()
    sales_df.groupby("Department")["Sales"].sum().plot(kind="bar")

    time_fig = plt.figure()
    sales_df.groupby("Date")["Sales"].sum().plot()

    return (store_fig, dept_fig, time_fig)

def analyze_customer_segments():
    return {
        'segment_counts': customer_df["Segment"].value_counts(),
        'segment_avg_spend': customer_df.groupby("Segment")["MonthlySpend"].mean(),
        'segment_loyalty': customer_df.groupby("Segment")["MonthlySpend"].mean().to_frame()
    }

def analyze_sales_correlations():
    corr = operational_df.corr(numeric_only=True)
    fig = plt.figure()
    plt.imshow(corr)
    return {
        'store_correlations': corr,
        'top_correlations': list(corr["AnnualSales"].items()),
        'correlation_fig': fig
    }

def compare_store_performance():
    ranking = operational_df.set_index("Store")["AnnualProfit"].sort_values(ascending=False)
    fig = plt.figure()
    ranking.plot(kind="bar")
    return {
        'efficiency_metrics': operational_df,
        'performance_ranking': ranking,
        'comparison_fig': fig
    }

def analyze_seasonal_patterns():
    sales_df["Month"] = sales_df["Date"].dt.month
    monthly = sales_df.groupby("Month")["Sales"].sum()
    fig = plt.figure()
    monthly.plot()
    return {
        'monthly_sales': monthly,
        'dow_sales': monthly,
        'seasonal_fig': fig
    }

def predict_store_sales():
    y = operational_df["AnnualSales"]
    x = np.arange(len(y))
    coeffs = np.polyfit(x, y, 1)
    pred = coeffs[0]*x + coeffs[1]
    return {
        'coefficients': {"trend": coeffs[0]},
        'r_squared': float(np.corrcoef(y, pred)[0,1]**2),
        'predictions': pd.Series(pred),
        'model_fig': plt.figure()
    }

def forecast_department_sales():
    trends = sales_df.groupby("Department")["Sales"].sum()
    return {
        'dept_trends': trends.to_frame(),
        'growth_rates': trends.pct_change(),
        'forecast_fig': plt.figure()
    }

def identify_profit_opportunities():
    combo = sales_df.groupby(["Store","Department"])["Profit"].sum().reset_index()
    return {
        'top_combinations': combo.head(10),
        'underperforming': combo.tail(10),
        'opportunity_score': combo.groupby("Store")["Profit"].sum()
    }

def develop_recommendations():
    return ["Improve marketing", "Focus on top stores", "Boost high-margin items", "Target key customers", "Optimize staffing"]

def generate_executive_summary():
    print("Summary complete.")

def main():
    analyze_sales_performance()
    visualize_sales_distribution()
    analyze_customer_segments()
    analyze_sales_correlations()
    compare_store_performance()
    analyze_seasonal_patterns()
    predict_store_sales()
    forecast_department_sales()
    identify_profit_opportunities()
    develop_recommendations()
    generate_executive_summary()
    plt.show()

if __name__ == "__main__":
    main()