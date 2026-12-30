import pandas as pd
import plotly.express as px
import streamlit as st
from lab import detect

st.set_page_config(page_title="Login review", layout="wide")
st.caption("SECURITY LAB   /   SYNTHETIC DATA")
st.title("Login review")
st.write("Flag a successful login after five or more failures on the same account within five minutes.")
left, right = st.columns(2)
end = left.slider("Sam's successful login (seconds)", 121, 360, 150)
account = right.selectbox("Account", ["All", "sam", "lee"])
events = sorted([(t, "sam", "failure") for t in (0, 30, 60, 90, 120)] +
                [(10, "lee", "failure"), (20, "lee", "success"), (end, "sam", "success")])
events = [e for e in events if account in ("All", e[1])]
alerts = list(detect(events))
df = pd.DataFrame(events, columns=["Second", "Account", "Outcome"])
for col, label, value in zip(st.columns(3), ["Events", "Failed logins", "Alerts"],
                             [len(df), sum(df.Outcome == "failure"), len(alerts)]):
    col.metric(label, value, border=True)
if alerts:
    for second, name, times in alerts:
        st.warning(f"Review **{name}** · Success at {second}s after failures at " +
                   ", ".join(f"{t}s" for t in times) + ". Verify the activity with the account owner.")
else:
    st.success("No login in this view meets the alert rule.")
fig = px.scatter(df, x="Second", y="Account", color="Outcome", symbol="Outcome",
                 color_discrete_map={"failure": "#E66745", "success": "#009B89"})
fig.update_traces(marker_size=14)
fig.update_layout(height=260, margin=dict(t=20,b=10), xaxis_range=[-10,370])
st.plotly_chart(fig, width="stretch")
st.info("Try All accounts at 300 seconds, then 301. The first failure counts at exactly five minutes and expires one second later.")
st.dataframe(df, hide_index=True, width="stretch")
st.download_button("Download filtered events", df.to_csv(index=False), "events.csv", "text/csv")
