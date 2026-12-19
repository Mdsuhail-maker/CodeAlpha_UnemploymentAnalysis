from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
BASE=Path(__file__).parent; OUT=BASE/"outputs"; OUT.mkdir(exist_ok=True)
df=pd.read_csv(BASE/"unemployment_demo.csv")
df["date"]=pd.to_datetime(df["date"],errors="coerce")
df["unemployment_rate_percent"]=pd.to_numeric(df["unemployment_rate_percent"],errors="coerce")
df=df.dropna(subset=["date","unemployment_rate_percent"]).sort_values("date")
df=df[df["unemployment_rate_percent"].between(0,100)]
pre=df[(df.date>="2019-01-01")&(df.date<"2020-03-01")]["unemployment_rate_percent"]
cov=df[(df.date>="2020-04-01")&(df.date<="2020-08-01")]["unemployment_rate_percent"]
summary=("Rows after cleaning: "+str(len(df))+"\n"
         f"Overall mean unemployment: {df.unemployment_rate_percent.mean():.2f}%\n"
         f"Pre-COVID comparison window mean: {pre.mean():.2f}%\n"
         f"Illustrative COVID window mean: {cov.mean():.2f}%\n"
         "Reminder: included dataset is synthetic and not suitable for factual policy claims.\n")
print(summary); (OUT/"summary.txt").write_text(summary,encoding="utf-8")
plt.figure(figsize=(10,5)); plt.plot(df.date,df.unemployment_rate_percent,label="Rate")
plt.axvspan(pd.Timestamp("2020-04-01"),pd.Timestamp("2020-08-31"),alpha=.18,label="Illustrative COVID window")
plt.xlabel("Month"); plt.ylabel("Unemployment rate (%)"); plt.title("Monthly Unemployment Trend (Synthetic Demo)")
plt.legend(); plt.tight_layout(); plt.savefig(OUT/"unemployment_trend.png",dpi=160); plt.close()
