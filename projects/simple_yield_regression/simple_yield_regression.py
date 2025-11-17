import pandas as pd
from datetime import datetime
import statsmodels.api as sm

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

#Takes our df with changes and runs OLS regression
def run_regression(df):
    X = df["DGS5_change"]
    y = df["DGS10_change"]
    X = sm.add_constant(X)  #add constant term for intercept
    model = sm.OLS(y, X).fit()
    print(model.summary())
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

def main():
    data = download_yields(start_date="2015-01-01")
    data = change_in_yield(data)    

    ##Note DGS5 returns market yield on 5-year Treasury securities
    #print("Downloaded data shape:", data.shape)
    #print(data.head())
    #print(data.tail())
    model = run_regression(data)
    stats = extract_stats(model)
    print("Extracted Stats:")
    for k, v in stats.items(): #format print
        print(f"{k:>15}: {v:.6f}")

if __name__ == "__main__":
    main()