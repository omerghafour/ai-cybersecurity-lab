import pandas as pd
import plotly.express as px
import streamlit as st
from lab import detect

st.set_page_config(page_title="Security lab", layout="wide")
st.caption("SECURITY LAB   /   SYNTHETIC DATA")
st.title("Incident review")
case = st.radio("Choose a scenario", ["Login review", "Admin access", "Unfamiliar location"], horizontal=True)
if case == "Login review":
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
        for name, second, times in alerts:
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
elif case == "Unfamiliar location":
    st.write("Lee usually signs in from London. A second login appears nine minutes later.")
    vpn = st.toggle("Second login matches a verified company VPN exit")
    st.table([{"UTC": "08:00", "City": "London", "Device": "L12"},
              {"UTC": "08:09", "City": "Tokyo", "Device": "L12"}])
    if vpn:
        st.info("VPN routing could explain the location change. Confirm the session with Lee before closing.")
    else:
        st.warning("Review the location change. Check VPN records and MFA activity before assuming travel or compromise.")
else:
    st.write("Sam received administrator access at 09:15 UTC.")
    approved = st.toggle("Verified approval for Sam and this role")
    minute = st.slider("Minutes since grant", 0, 90, 45)
    st.table([{"Account": "sam", "Previous role": "Viewer", "New role": "Admin", "Allowed duration": "30 min"}])
    if not approved:
        st.warning("Approval missing. Confirm the grant with the resource owner and review the audit log.")
    elif minute >= 30:
        st.warning("Approval expired. Check whether temporary access was removed on time.")
    else:
        st.success(f"Within the approved window. Verify removal in {30-minute} minutes.")
