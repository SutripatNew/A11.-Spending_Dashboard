# ========================================== Step 1 : Connect Database ==========================================

from sqlalchemy import create_engine, text, DECIMAL
import urllib
import pandas as pd

# ตั้งค่า connection
params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=TDWPOWERBI;"   
    "DATABASE=TNTL_TEST;"
    "UID=tntlbiadmin;"             # SQL Login user
    "PWD=admin@123;"  # รหัสผ่าน
)
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

# ----------- คำสั่ง SQL ลบข้อมูล 3 เดือนย้อนหลัง -----------
delete_query = """
    DELETE FROM dbo.STG_FACT_CAPEX 
    """
# รันคำสั่ง
with engine.begin() as conn:
    conn.execute(text(delete_query))
# ----------------------- END -------------------------


# เขียน SQL Query
sql_query = """
    SELECT * 
    FROM dbo.STG_FACT_CAPEX
    """

# แสดงผลลัพธ์
df_capex_tb = pd.read_sql(sql_query, engine)
df_capex_tb

# ========================================== Step 2 : Extract & Transform File Capex ==========================================
import pandas as pd
from datetime import datetime

YEAR = datetime.now().year
path = fr'E:\OneDrive\Thainamthip\Thainamthip\inOne Stream Leaders - inOne N-1 Direct Report - Budget\{YEAR}\{YEAR}_CAPEX.xlsx'
# path = r'E:\OneDrive\Thainamthip\Thainamthip\inOne Stream Leaders - inOne N-1 Direct Report - Budget\CAPEX_Template.xlsx'
df_capex = pd.read_excel(path, 
                            sheet_name='CAPEX_Stream',
                            engine='openpyxl',
                            skiprows=[1, 2, 3, 4])      # skip row 2-5

# df_capex.columns
df_capex = df_capex[['WBS_Code', 'WBS_Desc', 'Team', 'Func',
       'Ori_CC_Code', 'Ori_CC_Name', 'Ori_BG_Amt', 'Trans_Act', 'Trans_Desc',
       'Trans_K2_Doc_No', 'Trans_K2_Date', 'Trans_Amt', 'Total_BG', 'Blank',
       'Quotation_No', 'Asset_Type', 'Blank2', 'Rls_K2_Date', 'Rls_K2_Doc_No',
       'Rls_Desc', 'Rls_K2_Release_Amt', 'Bal_After_Rls', 'PR_Date', 'PR_No',
       'PR_Desc', 'PR_Act_Ori', 'PR_Currency', 'PR_Exc_Rate', 'PR_Act_THB',
       'PO_No', 'PO_Desc', 'PO_Amt_Ori', 'PO_Currency', 'PO_Exc_Rate',
       'PO_Amt_THB', 'Inv_Amt_THB', 'Paid_Amt_THB', 'Ref_N_Nice', 'Remark']]

df_capex = df_capex[(df_capex['WBS_Code'] != "") & (df_capex['WBS_Code'].notna())]
df_capex.head(5)


# ========================================== Step 3 : Load File Capex ==========================================
df_capex.to_sql('STG_FACT_CAPEX', 
              engine, 
              if_exists='replace', # append 
              index=False, 
              # dtype={"PRICE": DECIMAL(18, 2)} # กำหนัดหรือไม่ก็ได้ (กำหนดเพราะข้อมูลเราได้ text)
            )	