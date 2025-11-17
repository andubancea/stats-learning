import pandas as pd
from datetime import datetime
import statsmodels.api as sm
import matplotlib.pyplot as plt
import statsmodels.graphics.gofplots as gof
import numpy as np
from scipy.stats import norm

#Function to download yields, returns cleaned dataframe with observation_data as index, DSG5, DSG10
def download_yields(start_date, end_date = None):
    
    #FRED data URLs
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS5,DGS10"
    df = pd.read_csv(url)

    #set dates as index and clean data
    df["observation_date"] = pd.to_datetime(df["observation_date"])
    df = df.set_index("observation_date")
    df = df.replace(".", pd.NA)
    df = df.astype(float)

    if end_date is None:
        end_date = datetime.today()

    ##Filter by dates and drop NA values
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)
    df = df.loc[(df.index >= start_date) & (df.index <= end_date)]
    df = df.dropna()
    
    return df

#Gets change in yield, adds columns DGS5_change and DGS10_change
def change_in_yield(df):
    df["DGS5_change"] = df["DGS5"].diff()
    df["DGS10_change"] = df["DGS10"].diff()
    df = df.dropna()  #drop NA values created in first row
    return df

#Takes our df with changes in yield and runs OLS regression
def run_regression(df):
    X = df["DGS5_change"]
    y = df["DGS10_change"]
    X = sm.add_constant(X)  #add constant term for intercept
    model = sm.OLS(y, X).fit()
    return model

#return dictionary of key stats
def extract_stats(model):
    stats = {
        "intercept": model.params["const"],
        "slope": model.params["DGS5_change"],
        "t_stat_slope": model.tvalues["DGS5_change"],
        "p_value_slope": model.pvalues["DGS5_change"],
        "r_squared": model.rsquared,
        "adj_r_squared": model.rsquared_adj,
        "num_observations": model.nobs
    }
    return stats

#function to plot residuals vs fitted
def residuals_vs_fitted(model):
    fitted_vals = model.fittedvalues
    residuals = model.resid

    plt.scatter(fitted_vals, residuals)
    plt.axhline(0, color='red', linestyle='--')
    plt.xlabel('Fitted Values')
    plt.ylabel('Residuals')
    plt.title('Residuals vs Fitted Values')
    plt.show()

#qq plot
def qq_plot(model):
    ##Standarizing residuals so that scale of residuals does not affect appearance of qq plot
    resid = (model.resid - model.resid.mean()) / model.resid.std()

    gof.qqplot(resid, line ='45')
    plt.title('Q-Q Plot of Residuals')
    plt.tight_layout()
    plt.show()

#relative frequency of residuals
def residuals_histogram(model):
    resid = model.resid
    plt.hist(resid, bins=100, density=True, alpha=0.7, color='g')
    plt.yscale('log')  #use log scale for y axis so tails don't get flattened
    plt.xlabel('Residuals')
    plt.ylabel('Relative Frequency (log scale)')
    plt.title('Histogram of Residuals')
    plt.show()

#Last visual check for heteroskedasticity
def scale_location_plot(model):
    fitted_vals = model.fittedvalues
    sqrt_abs_residuals = np.sqrt(np.abs(model.resid))

    plt.scatter(fitted_vals, sqrt_abs_residuals)
    plt.axhline(0, color='red', linestyle='--')
    plt.xlabel('Fitted Values')
    plt.ylabel('Sqrt(abs Residuals)')
    plt.title('Scale-Location Plot')
    plt.show()


def main():
    data = download_yields(start_date="2015-01-01")
    data = change_in_yield(data)    

    #Get and print regression results
    model = run_regression(data)
    print(model.summary())
    stats = extract_stats(model)
    print("Extracted Stats:")
    for k, v in stats.items(): #format print
        print(f"{k:>15}: {v:.6f}")

    #Plot diagnostics
    residuals_vs_fitted(model)
    qq_plot(model)
    residuals_histogram(model)
    scale_location_plot(model)

if __name__ == "__main__":
    main()