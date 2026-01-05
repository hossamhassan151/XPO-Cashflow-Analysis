from sqlalchemy import create_engine

import urllib
from sqlalchemy import create_engine

def get_engine(database, server=r"localhost\SQLEXPRESS"):
    # 1. نكتب نص اتصال ODBC التقليدي أولاً
    # تأكد من وضع اسم الـ Driver بين أقواس { }
    connection_string = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
        f"Encrypt=no;"
    )
    
    # 2. نقوم بعمل URL Encoding لنص الاتصال
    quoted_conn_str = urllib.parse.quote_plus(connection_string)
    
    # 3. ننشئ الرابط النهائي لـ SQLAlchemy
    engine_url = f"mssql+pyodbc:///?odbc_connect={quoted_conn_str}"
    
    engine = create_engine(engine_url)
    return engine

def save_to_sql(df, table_name, engine):
    """
    حفظ DataFrame في SQL Server
    Params:
        df: DataFrame
        table_name: اسم الجدول في SQL
        engine: SQLAlchemy engine
    """
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    print(f"✅ Data saved to table '{table_name}' successfully")
