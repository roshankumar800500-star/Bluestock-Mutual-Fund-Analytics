import pandas as pd
import requests

import os
os.chdir("..")

fund_master = pd.read_csv("01_fund_master.csv")
nav_history = pd.read_csv("02_nav_history.csv")
aum_by_fund_house = pd.read_csv("03_aum_by_fund_house.csv")
monthly_sip_inflows = pd.read_csv("04_monthly_sip_inflows.csv")
category_inflows = pd.read_csv("05_category_inflows.csv")
industry_folio_count = pd.read_csv("06_industry_folio_count.csv")
scheme_performance = pd.read_csv("07_scheme_performance.csv")
investor_transactions = pd.read_csv("08_investor_transactions.csv")
portfolio_holdings = pd.read_csv("09_portfolio_holdings.csv")
benchmark_indices = pd.read_csv("10_benchmark_indices.csv")

fund_master["launch_date"] = pd.to_datetime(fund_master["launch_date"])
nav_history["date"] = pd.to_datetime(nav_history["date"])
aum_by_fund_house["date"] = pd.to_datetime(aum_by_fund_house["date"])
monthly_sip_inflows["month"] = pd.to_datetime(monthly_sip_inflows["month"])
category_inflows["month"] = pd.to_datetime(category_inflows["month"])
industry_folio_count["month"] = pd.to_datetime(industry_folio_count["month"])
investor_transactions["transaction_date"] = pd.to_datetime(investor_transactions["transaction_date"])
portfolio_holdings["portfolio_date"] = pd.to_datetime(portfolio_holdings["portfolio_date"])
benchmark_indices["date"] = pd.to_datetime(benchmark_indices["date"])

print("All datasets loaded successfully.")