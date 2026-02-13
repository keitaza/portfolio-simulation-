#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np

# Inputs
weights = np.array([0.4, 0.35, 0.25])  # portfolio weights
returns = np.array([0.08, 0.12, 0.15])  # expected returns of assets

# Output: portfolio return
portfolio_return = np.sum(weights * returns)
print(f"Portfolio Return: {portfolio_return:.2%}")


# In[9]:


# Sensitivity for Asset 1
asset1_range = np.linspace(0.05, 0.11, 7)  # from 5% to 11%
portfolio_sensitivity = []

for r1 in asset1_range:
    new_returns = np.array([r1, returns[1], returns[2]])
    portfolio_sensitivity.append(np.sum(weights * new_returns))

portfolio_sensitivity = np.array(portfolio_sensitivity)
print("Portfolio Sensitivity Values:", portfolio_sensitivity)


# In[ ]:





# In[6]:


#Step 3: Visualize sensitivity
import matplotlib.pyplot as plt

plt.plot(asset1_range, portfolio_sensitivity, marker='o')
plt.title('Sensitivity of Portfolio Return to Asset 1 Return')
plt.xlabel('Asset 1 Return')
plt.ylabel('Portfolio Return')
plt.grid(True)
plt.show()


# In[7]:


asset2_range = np.linspace(0.10, 0.14, 5)
heatmap = np.zeros((len(asset1_range), len(asset2_range)))

for i, r1 in enumerate(asset1_range):
    for j, r2 in enumerate(asset2_range):
        new_returns = np.array([r1, r2, returns[2]])
        heatmap[i,j] = np.sum(weights * new_returns)

plt.imshow(heatmap, origin='lower', cmap='YlGnBu', extent=[0.10,0.14,0.05,0.11], aspect='auto')
plt.colorbar(label='Portfolio Return')
plt.xlabel('Asset 2 Return')
plt.ylabel('Asset 1 Return')
plt.title('Portfolio Sensitivity Heatmap')
plt.show()


# In[10]:


import numpy as np

# Sample simulated portfolio returns
portfolio_returns = np.array([0.08, 0.12, 0.10, -0.05, 0.15])

# KPIs
# “A portfolio has a 1-day 95% VaR of $10,000. This means there’s a 95% chance that the portfolio won’t lose more than $10,000 in one day.”
avg_return = np.mean(portfolio_returns)
volatility = np.std(portfolio_returns)
var_95 = np.percentile(portfolio_returns, 5)
profitable_scenarios = np.sum(portfolio_returns > 0)

print(f"Avg Return: {avg_return:.2%}")
print(f"Volatility: {volatility:.2%}")
print(f"5% VaR: {var_95:.2%}")
print(f"Profitable Scenarios: {profitable_scenarios}/{len(portfolio_returns)}")


# In[ ]:


# It tells you there is a 5% chance that your portfolio will lose more than this amount.
# This is a 95% confidence VaR (because 5% = 100% – 95%).
# 2.40% means: if your portfolio is worth $100, you could lose up to $2.40 in a single period (day, week, etc., depending on your model).


# Use Excel formulas in Excel:
# 
# AVERAGE(B2:B6) → Avg Return
# 
# STDEV.P(B2:B6) → Volatility
# 
# PERCENTILE(B2:B6,0.05) → 5% VaR
# 
# COUNTIF(B2:B6,">0") → Profitable Scenarios

# In[ ]:




