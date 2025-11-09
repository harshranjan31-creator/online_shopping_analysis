# 🛒 Online Shopping Customer Behavior Analysis (November–December)

## 🎯 Project Overview
This project analyzes **online customer behavior** during **November and December**, the busiest shopping months of the year.  
The goal is to help the **marketing team** understand:
1. **Purchase rates** of returning vs. new customers  
2. **Correlations** among time spent on different types of website pages  
3. The **probability of achieving sales targets** under a new campaign strategy  

---

## 📂 Project Structure
online_shopping_analysis/
│
├── data/
│ └── online_shopping_session_data.csv
│
├── scripts/
│ ├── online_shopping_analysis.py # main analysis pipeline
│ └── binomial_plot.py # visualization module
│
├── visualizations/
│ └── binomial_distribution_returning_customers.png
│
├── outputs/
│ └── results_summary.txt
│
└── README.md

---

## ⚙️ **Features**

| Task | Description | Output |
|------|--------------|--------|
| **Purchase Rate Calculation** | Computes average purchase likelihood for `Returning_Customer` and `New_Customer` | `purchase_rates = {"Returning_Customer": x, "New_Customer": y}` |
| **Correlation Analysis** | Finds strongest correlation between time spent on Administrative, Informational, and Product pages for returning users | `top_correlation = {"pair": ("X_Duration", "Y_Duration"), "correlation": r}` |
| **Sales Probability Estimation** | Simulates the chance of achieving ≥100 sales under a 15% campaign boost | `prob_at_least_100_sales = z` |
| **Visualization** | Plots Binomial Probability Distribution for the campaign scenario | Saved in `/visualizations/binomial_distribution_returning_customers.png` |

---

## 📊 **Example Results**

```python
purchase_rates = {"Returning_Customer": 0.254, "New_Customer": 0.276}
top_correlation = {"pair": ("Informational_Duration", "ProductRelated_Duration"), "correlation": 0.345}
prob_at_least_100_sales = 0.872
