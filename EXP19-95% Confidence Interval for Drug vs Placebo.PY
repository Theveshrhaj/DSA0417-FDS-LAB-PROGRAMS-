import numpy as np
import scipy.stats as stats

drug = list(map(float, input("Enter drug group reductions: ").split()))
placebo = list(map(float, input("Enter placebo group reductions: ").split()))

confidence = 0.95

def confidence_interval(data):
    mean = np.mean(data)
    sem = stats.sem(data)
    margin = sem * stats.t.ppf((1 + confidence) / 2, len(data)-1)
    return mean - margin, mean + margin

drug_ci = confidence_interval(drug)
placebo_ci = confidence_interval(placebo)

print("\n95% CI for Drug Group:", drug_ci)
print("95% CI for Placebo Group:", placebo_ci)