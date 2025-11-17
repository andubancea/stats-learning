# Simple Yield Regression

Goal (Day 1)
- Download DGS5 and DGS10 from FRED
- Compute daily changes
- Predict change in 10year yield using change in 5 year yield
- Inspect coefficients, get summary stats, and form residual plots
-interpret summary stats

Interpretation Day 1:
-Intercept is statistically indistisinguishable from 0 (see 95% CI), expected since we are using change to predict change, thus when change in 5 year yield is 0 change in 10 year yield is also about 0.
- Change in 5 yield strongly predicts change in 10 year yield. 1 bps change in 5 yr yield is correlated to an approximately 0.89 bps change in 10yr yield. Predictor is statistically significant and confidence interval is narrow.
- ~87% of the variance in change in 10yr yield can be attributed to change in 5yr yield, very strong co-movement accross maturities.


Goal (Day 2)
-residual diagnostic tests

