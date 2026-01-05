from scripts.fetch_data import fetch_xpo_cashflow
from scripts.clean_data import read_csv, clean_data
from scripts.transform import wide_to_long
from scripts.sql_ops import get_engine, save_to_sql

# ---------------------------
# 1️⃣ قراءة CSV الخام
# ---------------------------
def main():
    fetch_xpo_cashflow()
    # ملفات CSV
    
    raw_file = "data/raw/xpo_cashflow_quarterly_raw.csv"

    # قراءة CSV
    df_raw = read_csv(raw_file)

    # تنظيف البيانات
    df_clean = clean_data(df_raw)

    # تحويل Wide → Long
    df_long = wide_to_long(df_clean)

    # الاتصال بقاعدة البيانات
    database = "FinancialDB"
    engine = get_engine(database)
    print("✅ SQLAlchemy engine created successfully")

    # حفظ الداتا في SQL Server
    save_to_sql(df_long, "cashflow", engine)


if __name__ == "__main__":
    main()