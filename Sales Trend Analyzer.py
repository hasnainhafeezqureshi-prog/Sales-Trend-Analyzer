import numpy as np

# LIST FOR STORING MONTH NAMES
months = np.array(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])

# GENERATING RANDOM SALES DATA
np.random.seed(42)
sales = np.random.randint(100, 1001, (12,3))
print(sales)

# CALCULATING MONTHLY TOTAL SALES
monthly_total_sales = np.sum(sales, axis=1)
print(f'Monthly Total Sales In Order: {monthly_total_sales}')
print()

# FINDING THE BEST AND WORST MONTH OF SALE
best_month_index = np.argmax(monthly_total_sales)
print(f'Best month was {months[best_month_index]} with {monthly_total_sales[best_month_index]} total sales.')

worst_month_index = np.argmin(monthly_total_sales)
print(f'Worst month was {months[worst_month_index]} with {monthly_total_sales[worst_month_index]} total sales.')
print()

# COMPUTING CUMULATIVE SALES OVER THE YEAR
cum_sales = np.cumsum(monthly_total_sales)
print(f'Cumulative sales for all months: {cum_sales}')
print()

# FILTERING MONTHS WHERE ANY PRODUCT SOLD BELOW THRESHOLD LEVEL
below_hold_bool = np.any(sales < 200, axis=1)
below_hold_indices = np.where(below_hold_bool)[0]
print(f'Following are the months where any product had number of sales lower than threshold:\n{months[below_hold_indices]}')