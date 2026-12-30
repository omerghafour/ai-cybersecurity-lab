import streamlit as st

st.set_page_config(page_title="Incident review")
st.caption("SECURITY LAB   /   SYNTHETIC INCIDENTS")
st.title("Incident review")
case = st.radio("Investigation", ["Unfamiliar location", "Admin access"], horizontal=True)
if case == "Unfamiliar location":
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
