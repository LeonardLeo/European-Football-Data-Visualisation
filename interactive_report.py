from pathlib import Path
import csv
import json
import math
SOURCE=Path("datasets/Big 5 European football leagues teams stats.csv")
FIELDS=("competition","season","squad","games","wins","draws","losses","goals_for","goals_against","points")
def read_data():
    rows=[]
    seen=set()
    with SOURCE.open(encoding="utf-8-sig",newline="") as stream:
        for row in csv.DictReader(stream):
            key=(row["competition"],row["season"],row["squad"])
            if key in seen:raise ValueError("Duplicate team-season")
            seen.add(key)
            nums=[int(row[f]) for f in FIELDS[3:]]
            games,w,d,l,gf,ga,points=nums
            if games<=0 or min(nums[1:])<0 or games!=w+d+l:
                raise ValueError(f"Invalid match counts: {key}")
            rows.append([*key,*nums])
    if not rows:raise ValueError("No source records")
    return rows
def build(output=Path("results/explorer.html")):
    data=json.dumps(read_data(),ensure_ascii=True).replace("<","\\u003c")
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(Path("explorer.html").read_text(encoding="utf-8").replace("__DATA__",data,1),encoding="utf-8")
    return output
if __name__=="__main__":print(build())
