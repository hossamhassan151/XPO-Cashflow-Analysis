import pandas as pd

def read_csv(file_path):
    """
    قراءة CSV وتحويله DataFrame
    """
    df = pd.read_csv(file_path, index_col=0)
    return df


def clean_data(df):
    """
    اختيار البنود المهمة وتنظيف الداتا
    """
    important_items = [
        "Operating Cash Flow",
        "Investing Cash Flow",
        "Capital Expenditure",
        "Free Cash Flow",
        "End Cash Position",
        "Beginning Cash Position"
    ]

    df_clean = df.loc[important_items]
    df_clean = df_clean.rename(index={"Capital Expenditure": "CapEx"})
    df_clean = df_clean.astype(float)

    return df_clean


