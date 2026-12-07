# Fashion Retail Demand Forecasting & Budget Optimizer

End-to-end project on a **synthetic** Pakistani fashion-retail business: demand forecasting,
purchase-budget optimization, customer and campaign analytics, and a Streamlit dashboard.

[Live Demo](https://fashion-retail-forecasting-web.vercel.app)
![Project Workflow](assets/workflow.png)

## Overview
The project forecasts product demand for the next 4 and 8 weeks and recommends how to spend a
purchase budget (PKR) across products to maximise profit. The notebook covers data creation,
EDA, forecasting, optimization, and customer/campaign analytics. The dashboard serves the results.

## Key Features
- Category-level 4-week forecast: 14.2% WAPE vs 18.8% baseline
- Product-level forecast: 44.5% WAPE vs 60.9% naive, with a calibration factor for under-forecasting
- Budget optimizer: picks purchase quantities by profit per rupee, checked against an exact MILP solver
- Backtest on 2025: the plan realises about 72% of expected profit, so the dashboard reports a risk-adjusted profit
- Customer segmentation: K-Means on recency, frequency and spend
- Campaign analysis: discounts of 10% and above lose money on average
- Budget Advisor: compares the AI plan with "expensive first" and "cheap first" plans
## Dashboard Screenshots

### Home
![Home 1](assets/homee-1.png)
![Home 2](assets/homee-2.png)

### Demand Forecast
![Demand Forecast](assets/demand-forecast.png)

### Inventory
![Inventory](assets/inventory.png)

### Campaigns
![Campaigns](assets/compaign.png)

## How It Works
1. Synthetic data for sales, customers, products, marketing, inventory and competitors.
2. Weekly demand tables with calendar, campaign and lag features; time-based train/test split.
3. Gradient Boosting (category) and Poisson HistGradientBoosting (product) forecasts.
4. The optimizer allocates the budget to maximise profit.
5. Rolling backtest and robustness checks; results exported to the dashboard.

## Project Structure
- `app/` Streamlit dashboard (app.py, dashboard HTML, advisor_data.json)
- `notebooks/` full analysis notebook and its requirements
- `assets/` images

## How to Run
Dashboard:

    pip install -r requirements.txt
    streamlit run app/app.py

Notebook:

    pip install -r notebooks/requirements.txt

Then open the notebook and use Restart & Run All. It generates its own data.

