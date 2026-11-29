# Tennis Match Analytics

AI-assisted coaching portfolio prototype. Four synthetic match summaries per fictional player (36 total), using the same demo IDs as Tennis Player Development. Computes pooled serve, return and net percentages from counts rather than averaging match percentages. Winner/error balance is descriptive, not a causal measure of performance.

## Run

```bash
pip install -r requirements.txt
python -m unittest -v
streamlit run app.py
```

No real match records, point-level shot locations, match outcomes or validated tactical recommendations. Dashboard and CI runtime verification pending. Private authorized match data could be imported in a future version after validation and access controls.
