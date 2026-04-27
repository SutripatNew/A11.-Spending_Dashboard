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
    DELETE FROM dbo.WBSMaster 
    """
# รันคำสั่ง
with engine.begin() as conn:
    conn.execute(text(delete_query))
# ----------------------- END -------------------------


# เขียน SQL Query
sql_query = """
    SELECT * 
    FROM dbo.WBSMaster
    """

# แสดงผลลัพธ์
df_wbs_tb = pd.read_sql(sql_query, engine)
df_wbs_tb

# ========================================== Step 2 : Extract & Transform File WBS Master ==========================================
import pandas as pd
from datetime import datetime

YEAR = datetime.now().year
path = fr'E:\OneDrive\Thainamthip\Thainamthip\inOne Stream Leaders - inOne N-1 Direct Report - Budget\{YEAR}\{YEAR}_CAPEX.xlsx'
# path = r'E:\OneDrive\Thainamthip\Thainamthip\inOne Stream Leaders - inOne N-1 Direct Report - Budget\CAPEX_Template.xlsx'
df_WBSMaster = pd.read_excel(path, 
                            sheet_name='WBS',
                            engine='openpyxl',
                            skiprows=[1, 2, 3, 4])      # skip row 2-5

# df_WBSMaster.columns
df_WBSMaster = df_WBSMaster[['WBS_Code', 'WBS_Desc', 'WBS_Year', 'BussFunc',
       'Ori_CC_Code', 'Ori_CC_Name', 'Ori_BG_Amt', 'Status', 'Project',
       'Product', 'ITTeam', 'ITAVP', 'Market']]

df_WBSMaster = df_WBSMaster[(df_WBSMaster['WBS_Code'] != "") & (df_WBSMaster['WBS_Code'].notna())]
# df_WBSMaster.head(5)


# ========================================== Step 3 : Load File Capex ==========================================
df_capex.to_sql('WBSMaster', 
              engine, 
              if_exists='replace', # append 
              index=False, 
              # dtype={"PRICE": DECIMAL(18, 2)} # กำหนัดหรือไม่ก็ได้ (กำหนดเพราะข้อมูลเราได้ text)
            )	