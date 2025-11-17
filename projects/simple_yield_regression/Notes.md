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


Goals (Day 2)
-Detect nonlearity, heteroskedasticity, autocorrelation, skew, fat tails, and multimodality through visual residual analysis
-Identify outliers using studentized residuals
-Assess whether linear model is mis-specified

Interpretation Day 2: 
Residuals vs Fitted: Has funnel shape, indicating heteroskadicity residual variance appears greates at changet in yield of ~0.15. Some outliers exist, to be inspected later. No curvature, so model appears linear. No structural breaks.
-Heteroskedacity usually leads to standard error underestamites, so our t-score and p-value for slope may be overstating the significance of our predictor
Q-Q Plot: Q-Q plot clearly shows very thick tails and one extreme outliar. This means that our residuals are not normal, and we have more extreme values on both ends of the distribution. I.e We have more extremely large and extremely small residuals then we would if the residuals were normally distributed. Chart doesn't indicate any skew. We have one very significan't outlying data point who'se residual is 6 standard deviations above the mean