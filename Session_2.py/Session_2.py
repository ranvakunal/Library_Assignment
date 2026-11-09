
# ==============================================================================
"""SESSION 2 - NumPy Foundations (Indexing , slicing , broadcasting)"""
# ==============================================================================



import numpy as np

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""Task 1: <p>Build `high_mask` as `units_sold > 40`, print the count of True and the matching values, then use fancy indexing with `[0, 3, 5]` to pull the rice, tea and dal rows into `top_items`. Create `stock_change = units_sold - 30`, use a boolean mask on a copy to set every negative value to 0, and print how many values changed. Constraint: Do not use loops.</p>"""
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



np.random.seed(42)
units_sold = np.random.randint(5, 60, size=(6, 7))


high_mask = units_sold > 40
print("Count of True values (> 40):", np.sum(high_mask))
print("Matching values:\n", units_sold[high_mask])


top_items = units_sold[[0, 3, 5], :]
print("\nTop items rows (rice, tea, dal):\n", top_items)


stock_change = units_sold - 30
stock_change_copy = stock_change.copy()
neg_mask = stock_change_copy < 0
stock_change_copy[neg_mask] = 0
print(f"\nNumber of negative stock values changed to 0: {np.sum(neg_mask)}")


#----------------------------------------------------------------------------------



#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""Task 2: <p>Create `price_col` as a (6, 1) array from a nested list of the prices 52, 44, 45, 380, 140, 120, then compute `revenue_inr = units_sold * price_col` (array-to-array broadcasting), `revenue_gst = revenue_inr * 1.05` (scalar) and `weekend_revenue = revenue_inr * day_factor` with `day_factor = np.array([1, 1, 1, 1, 1, 1.3, 1.4])`. Check that row 1 of `revenue_inr` equals `units_sold[1] * 44` with `np.array_equal`. Hint: Print `.shape` of both operands when a broadcast fails.</p>"""
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import numpy as np

np.random.seed(42)
units_sold = np.random.randint(5, 60, size=(6, 7))


price_col = np.array([[52], [44], [45], [380], [140], [120]])
revenue_inr = units_sold * price_col
revenue_gst = revenue_inr * 1.05  # Scalar broadcasting


is_equal = np.array_equal(revenue_inr[1], units_sold[1] * 44)
print("Row 1 revenue matches units_sold[1] * 44:", is_equal)


day_factor = np.array([1, 1, 1, 1, 1.3, 1.4])  
try:
    weekend_revenue = revenue_inr * day_factor
except ValueError as e:
    print("\nBroadcast failed as expected due to incompatible shapes!")
    print(f"Shape of revenue_inr: {revenue_inr.shape}")
    print(f"Shape of day_factor: {day_factor.shape}")


#-----------------------------------------------------------------------------------






#----------------------------------------------------------------------------------------------------
"""Task 3: <p>Scale `units_sold` item by item to the 0 to 1 range as `units_scaled`: subtract each row's minimum and divide by its range using `min(axis=1, keepdims=True)` and `max(axis=1, keepdims=True)`. Confirm every row has minimum 0 and maximum 1 with `np.allclose`. Run Restart & Run All and push to 's02_kirana_indexing' in your GitHub repo 'ds_analysis_portfolio'. Constraint: No loops and no extra libraries.</p>"""
#----------------------------------------------------------------------------------------------------

import numpy as np

np.random.seed(42)
units_sold = np.random.randint(5, 60, size=(6, 7))


min_vals = units_sold.min(axis=1, keepdims=True)
max_vals = units_sold.max(axis=1, keepdims=True)
units_scaled = (units_sold - min_vals) / (max_vals - min_vals)


print("All rows min close to 0:", np.allclose(units_scaled.min(axis=1), 0))
print("All rows max close to 1:", np.allclose(units_scaled.max(axis=1), 1))



#---------------------------------------------------------------------------------






