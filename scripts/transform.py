import os

def wide_to_long(df, save_path="data/processed/xpo_cashflow_long.csv"):
    """
    تحويل Wide → Long وحفظ CSV
    """
    df_long = df.reset_index().melt(
        id_vars="index",
        var_name="Period",
        value_name="Amount"
    ).rename(columns={"index":"CashFlow_Item"})
    
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    df_long.to_csv(save_path, index=False)
    return df_long 
