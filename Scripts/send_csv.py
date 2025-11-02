import pandas as pd
from sqlalchemy import create_engine
engine  = create_engine("mysql+mysqlconnector://root:Vijayimmortal@localhost/sports_analysis")
with engine.connect() as con:
    print("success")
Table = ["city","competitor_event","event","games","games_city","games_competitor","medal","noc_region","person","person_region","sport"]

for i in Table:
    df = pd.read_csv(f"{i}.csv")
    df.to_sql(i, con = engine , if_exists= "replace" , index=False)

print("Import success")