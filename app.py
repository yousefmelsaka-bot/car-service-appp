import streamlit as st

# Car Service Management App
# Mobile-friendly web app based on the team's original Python project.

st.set_page_config(
    page_title="Car Service Management",
    page_icon="🚗",
    layout="centered"
)

SERVICES = {
    "Oil Change": {"cost": 500, "repair_time": 1},
    "Tire Repair": {"cost": 300, "repair_time": 1},
    "Engine Repair": {"cost": 2000, "repair_time": 4},
    "Full Maintenance": {"cost": 1500, "repair_time": 3},
}

if "bookings" not in st.session_state:
    st.session_state.bookings = []

st.title("🚗 Car Service Management")
st.caption("Book maintenance, check waiting cars, and track repair status.")

tab_book, tab_waiting, tab_track, tab_update = st.tabs(
    ["📝 Book", "🚘 Waiting", "🔎 Track", "⚙️ Update"]
)

with tab_book:
    st.subheader("Book a Service")
    with st.form("booking_form"):
        customer_name = st.text_input("Customer name")
        car_model = st.text_input("Car model")
        service_name = st.selectbox("Choose service", list(SERVICES.keys()))
        submitted = st.form_submit_button("Book service", use_container_width=True)

    if submitted:
        if not customer_name.strip() or not car_model.strip():
            st.error("Please enter the customer name and car model.")
        else:
            service = SERVICES[service_name]
            waiting = sum(
                1 for booking in st.session_state.bookings
                if booking["status"] != "Ready"
            )
            estimated_time = service["repair_time"] + waiting
            booking = {
                "id": len(st.session_state.bookings) + 1,
                "name": customer_name.strip(),
                "car": car_model.strip(),
                "service": service_name,
                "cost": service["cost"],
                "time": estimated_time,
                "status": "Waiting",
            }
            st.session_state.bookings.append(booking)
            st.success(f"Booking successful! Your Booking ID is #{booking['id']}")
            st.write(f"**Customer:** {booking['name']}")
            st.write(f"**Car:** {booking['car']}")
            st.write(f"**Service:** {booking['service']}")
            st.write(f"**Estimated cost:** {booking['cost']} EGP")
            st.write(f"**Estimated time:** {booking['time']} hours")

with tab_waiting:
    st.subheader("Waiting Cars")
    waiting_count = sum(
        1 for booking in st.session_state.bookings
        if booking["status"] != "Ready"
    )
    st.metric("Cars not marked Ready", waiting_count)
    st.caption("This count includes both Waiting and In Progress bookings.")
    if st.session_state.bookings:
        st.dataframe(
            [
                {
                    "Booking ID": b["id"],
                    "Car": b["car"],
                    "Status": b["status"],
                }
                for b in st.session_state.bookings
                if b["status"] != "Ready"
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("There are no bookings yet.")

with tab_track:
    st.subheader("Track Repair Status")
    if st.session_state.bookings:
        track_id = st.number_input(
            "Enter Booking ID",
            min_value=1,
            max_value=len(st.session_state.bookings),
            step=1,
            key="track_id",
        )
        if st.button("Find booking", use_container_width=True):
            booking = st.session_state.bookings[int(track_id) - 1]
            st.write(f"**Customer:** {booking['name']}")
            st.write(f"**Car:** {booking['car']}")
            st.write(f"**Service:** {booking['service']}")
            st.write(f"**Status:** {booking['status']}")
            st.write(f"**Cost:** {booking['cost']} EGP")
            st.write(f"**Estimated time:** {booking['time']} hours")
            if booking["status"] == "Ready":
                st.success("Your car is ready!")
    else:
        st.info("No bookings are available to track yet.")

with tab_update:
    st.subheader("Update Repair Status")
    if st.session_state.bookings:
        booking_ids = [b["id"] for b in st.session_state.bookings]
        selected_id = st.selectbox("Choose Booking ID", booking_ids)
        new_status = st.selectbox(
            "New status", ["Waiting", "In Progress", "Ready"]
        )
        if st.button("Update status", use_container_width=True):
            booking = st.session_state.bookings[selected_id - 1]
            booking["status"] = new_status
            if new_status == "Ready":
                st.success(f"Booking #{selected_id}: Your car is ready!")
            else:
                st.success(f"Booking #{selected_id} status updated to {new_status}.")
    else:
        st.info("Create a booking first.")

st.divider()
st.caption("Car Service Management App | Team project")
st.warning(
    "Demo note: bookings are kept in the current app session. "
    "For a real service center, connect a database so bookings are saved permanently."
)
