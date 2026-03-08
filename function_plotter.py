import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Function Plotter", layout="wide")
st.title("Function Plotter")
st.markdown("Define two functions of **x**, plot them together, and see a value table.")

# --- Sidebar ---
with st.sidebar:
    st.header("Functions")
    st.markdown("Use `x` and NumPy (e.g. `np.sin(x)`, `x**2`).")
    f1_expr = st.text_input("f(x) =", value="np.sin(x)")
    f2_expr = st.text_input("g(x) =", value="x**2 / 10")

    st.header("x Range")
    col1, col2 = st.columns(2)
    with col1:
        x_min = st.number_input("x min", value=-5.0, step=0.5)
    with col2:
        x_max = st.number_input("x max", value=5.0, step=0.5)

    points = st.slider("Points", min_value=10, max_value=500, value=100)
    table_points = st.slider("Table rows", min_value=5, max_value=50, value=10)


def safe_eval(expr, x):
    try:
        result = eval(expr, {"__builtins__": {}}, {"np": np, "x": x})
        return np.array(result, dtype=float)
    except Exception as e:
        st.error(f"Error in `{expr}`: {e}")
        st.stop()


x_vals = np.linspace(x_min, x_max, points)
y1 = safe_eval(f1_expr, x_vals)
y2 = safe_eval(f2_expr, x_vals)

# --- Plot ---
st.subheader("Plot")
fig = go.Figure()
fig.add_trace(go.Scatter(x=x_vals, y=y1, mode="lines", name=f"f(x) = {f1_expr}", line=dict(color="#2ecc71", width=2)))
fig.add_trace(go.Scatter(x=x_vals, y=y2, mode="lines", name=f"g(x) = {f2_expr}", line=dict(color="#3498db", width=2)))
fig.update_layout(xaxis_title="x", yaxis_title="y", height=400, margin=dict(l=0, r=0, t=20, b=0))
st.plotly_chart(fig, width="stretch")

# --- Table ---
st.subheader("Value Table")
x_tbl = np.linspace(x_min, x_max, table_points)
df = pd.DataFrame({
    "x": np.round(x_tbl, 4),
    f"f(x) = {f1_expr}": np.round(safe_eval(f1_expr, x_tbl), 6),
    f"g(x) = {f2_expr}": np.round(safe_eval(f2_expr, x_tbl), 6),
})
st.dataframe(df, width="stretch", hide_index=True)

st.download_button("Download CSV", df.to_csv(index=False), "values.csv", "text/csv")
