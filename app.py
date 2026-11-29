import streamlit as st
import pandas as pd
from analytics import load, summarize
st.set_page_config(page_title="Tennis Match Lab", layout="wide")
st.title("Tennis Match Analytics")
st.caption("Synthetic match counts — no actual athlete records")

import os
import csv
from pathlib import Path

def private_labels():
    path = os.getenv("TENNIS_PRIVATE_ROSTER")
    if not path:
        return {}
    with open(Path(path), newline="", encoding="utf-8") as f:
        return {r["player_id"]: r["display_name"] for r in csv.DictReader(f)}

labels = private_labels()
if labels:
    st.warning("Private roster enabled. All performance values are simulated, not actual assessments. Do not share this screen.")
rows=load()
player=st.sidebar.selectbox("Player",sorted({r["player_id"] for r in rows}), format_func=lambda p: labels.get(p,p))
selected=[r for r in rows if r["player_id"]==player]
summary=summarize(selected)
for col,(key,value) in zip(st.columns(3),list(summary.items())[1:4]):
    col.metric(key.replace("_"," ").title(),f"{value}%")
st.json(summary)
df=pd.DataFrame(selected).set_index("match_id")
st.bar_chart(df[["winners","unforced_errors"]])
st.dataframe(df)
st.download_button("Export matches",df.to_csv(),"matches.csv","text/csv")
