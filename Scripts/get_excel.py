import pandas as pd
from sqlalchemy import create_engine
engine  = create_engine("mysql+mysqlconnector://root:Vijayimmortal@localhost/sports_analysis")
with engine.connect() as con:
    print("success")
Table = ["city","competitor_event","event","games","games_city","games_competitor","medal","noc_region","person","person_region","sport"]
sheets = []
for i in range(len(Table)):
    df = pd .read_sql(f"select * from {Table[i]};",engine)
    sheets.append(df)
with pd.ExcelWriter("Sports_data.xlsx") as writer:
    for i in range(len(Table)):
        sheets[i].to_excel(writer,sheet_name= Table[i],index = False)

print('excel file ready')