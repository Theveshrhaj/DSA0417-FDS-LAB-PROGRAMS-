import numpy as np
import scipy.stats as stats

A = list(map(float, input("Enter conversion rates for Design A: ").split()))
B = list(map(float, input("Enter conversion rates for Design B: ").split()))

t_stat, p_value = stats.ttest_ind(A, B)

print("\nT-Statistic:", t_stat)
print("P-Value:", p_value)

if p_value < 0.05:
    print("There is a statistically significant difference.")
else:
    print("No statistically significant difference.")