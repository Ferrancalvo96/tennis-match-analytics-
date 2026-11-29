import streamlit as st
import pandas as pd
from analytics import load, summarize
st.set_page_config(page_title="Tennis Match Lab", layout="wide")
st.title("Tennis Match Analytics")
st.caption("Synthetic match counts — no actual athlete records")
rows=load()
player=st.sidebar.selectbox("Player",sorted({r["player_id"] for r in rows}))
selected=[r for r in rows if r["player_id"]==player]
summary=summarize(selected)
for col,(key,value) in zip(st.columns(3),list(summary.items())[1:4]):
    col.metric(key.replace("_"," ").title(),f"{value}%")
st.json(summary)
df=pd.DataFrame(selected).set_index("match_id")
st.bar_chart(df[["winners","unforced_errors"]])
st.dataframe(df)
st.download_button("Export matches",df.to_csv(),"matches.csv","text/csv")
