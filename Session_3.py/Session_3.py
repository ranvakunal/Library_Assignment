
# ==============================================================================
"""SESSION 3 - NumPy Foundations (Matrix ops & Manipulation)"""
# ==============================================================================


import numpy as np

# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""Task 1: <p>Build the 3x3 brand-switching matrix `switch_p` for three tea brands: `[[0.7, 0.2, 0.1], [0.3, 0.5, 0.2], [0.2, 0.3, 0.5]]`. Print `np.linalg.det`, check `np.linalg.inv(switch_p) @ switch_p` equals `np.eye(3)` with `np.allclose`, then run `np.linalg.eig` on `switch_p.T` and normalise the eigenvector of eigenvalue 1 into `steady_share`, summing to 1. Hint: Eigenvectors are the columns of the second output; find the eigenvalue with `np.argmin(np.abs(vals - 1))` and take `.real`.</p>"""
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import numpy as np

switch_p = np.array([
    [0.7, 0.2, 0.1],
    [0.3, 0.5, 0.2],
    [0.2, 0.3, 0.5]
])


det_val = np.linalg.det(switch_p)
inv_product = switch_p @ np.linalg.inv(switch_p)
is_identity = np.allclose(inv_product, np.eye(3))

print("Determinant of switch_p:", det_val)
print("Switch_p dot its inverse is identity matrix:", is_identity)


vals, vecs = np.linalg.eig(switch_p)

idx = np.argmin(np.abs(vals - 1))
steady_share = vecs[:, idx].real

steady_share = steady_share / np.sum(steady_share)
print("Steady-state market shares:", steady_share)


#----------------------------------------------------------------------------------







# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""Task 2: <p>Generate a second week with `np.random.randint(5, 60, size=(6, 7))`, join the two weeks into `two_weeks` (6 x 14) with `np.concatenate`, build `stacked` (2 x 6 x 7) with `np.stack`, split `two_weeks` back with `np.split`, and assert the halves equal the originals. Change one element of `two_weeks.ravel()` and of `two_weeks.flatten()` and print `np.shares_memory` for each. Run Restart & Run All and push to 's03_kirana_matrix' in your GitHub repo 'ds_analysis_portfolio'.</p>"""
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



import numpy as np


np.random.seed(42)
units_sold = np.random.randint(5, 60, size=(6, 7))


units_sold_w2 = np.random.randint(5, 60, size=(6, 7))
two_weeks = np.concatenate((units_sold, units_sold_w2), axis=1) 
stacked = np.stack((units_sold, units_sold_w2), axis=0)         


half1, half2 = np.split(two_weeks, 2, axis=1)
assert np.allclose(half1, units_sold)
assert np.allclose(half2, units_sold_w2)
print("Split verification successful: Halves match original arrays!")


tw_ravel = two_weeks.ravel()
tw_flatten = two_weeks.flatten()

print("Shares memory with ravel()? ", np.shares_memory(two_weeks, tw_ravel))
print("Shares memory with flatten()?", np.shares_memory(two_weeks, tw_flatten))


#-----------------------------------------------------------------------------------



# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""Task 3: <p>Create 'kirana_matrix.ipynb' and regenerate `units_sold` and `price_inr` exactly as in Session 1 (seed 42). Compute the 7 daily revenues three ways: `price_inr.dot(units_sold)`, `np.matmul(price_inr, units_sold)` and `(units_sold * price_inr.reshape(6, 1)).sum(axis=0)`. Check all three match with `np.allclose`, then build `item_cosales = units_sold @ units_sold.T` and print its shape. Hint: `*` is element-wise, never matrix multiplication.</p>"""
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


import numpy as np


np.random.seed(42)
units_sold = np.random.randint(5, 60, size=(6, 7))
price_inr = np.array([52, 44, 45, 380, 140, 120])


rev_way1 = price_inr.dot(units_sold)
rev_way2 = np.matmul(price_inr, units_sold)
rev_way3 = (units_sold * price_inr.reshape(6, 1)).sum(axis=0)


print("Match Way 1 and Way 2:", np.allclose(rev_way1, rev_way2))
print("Match Way 1 and Way 3:", np.allclose(rev_way1, rev_way3))


item_cosales = units_sold @ units_sold.T
print("Item co-sales matrix shape:", item_cosales.shape)


#-----------------------------------------------------------------------------------



# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""Task 4: <p>Print a 6-row weekly summary table with each item's total, mean, median, standard deviation (`np.std` default, `ddof=0`) and variance, using the `axis` argument on `units_sold`. Then print the day number with the highest total units. Hint: `np.argmax` counts from 0, so add 1 for the day number. Constraint: Use NumPy only; do not convert to pandas.</p>"""
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import numpy as np

np.random.seed(42)
units_sold = np.random.randint(5, 60, size=(6, 7))


totals = units_sold.sum(axis=1)
means = units_sold.mean(axis=1)
medians = np.median(units_sold, axis=1)
stds = units_sold.std(axis=1, ddof=0)
vars_val = units_sold.var(axis=1, ddof=0)


daily_totals = units_sold.sum(axis=0)
best_day = np.argmax(daily_totals) + 1

print("--- 6-Row Weekly Item Summary ---")
print(f"{'Item Index':<12} | {'Total':<6} | {'Mean':<6} | {'Median':<6} | {'Std':<6} | {'Var':<6}")
print("-" * 55)
for i in range(len(totals)):
    print(f"{i:<12} | {totals[i]:<6} | {means[i]:<6.2f} | {medians[i]:<6.1f} | {stds[i]:<6.2f} | {vars_val[i]:<6.2f}")

print(f"\nDay number with the highest total units sold: Day {best_day}")

#----------------------------------------------------------------------------------


