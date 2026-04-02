import streamlit as st
import pandas as pd
import numpy as np

def show():
    st.title("📈 Analytics")

    data = pd.DataFrame(
        np.random.randn(50, 3),
        columns=["A", "B", "C"]
    )

    st.bar_chart(data)