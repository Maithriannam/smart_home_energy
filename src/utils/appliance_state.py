import streamlit as st

# Keeps state in session for each appliance
def get_appliance_state(name):
    if "appliance_states" not in st.session_state:
        st.session_state.appliance_states = {}
    return st.session_state.appliance_states.get(name, False)

def toggle_appliance(name, state):
    st.session_state.appliance_states[name] = state

def estimate_total_power(appliances):
    if "appliance_states" not in st.session_state:
        return 0
    return sum(watts for name, watts in appliances.items() if st.session_state.appliance_states.get(name, False))
