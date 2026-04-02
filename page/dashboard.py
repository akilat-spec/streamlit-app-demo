import streamlit as st
import pandas as pd
import numpy as np

def show():
    st.title("📊 Dashboard")

    data = pd.DataFrame({
        "Day": range(1, 11),
        "Sales": np.random.randint(100, 500, 10)
    })

    st.line_chart(data.set_index("Day"))