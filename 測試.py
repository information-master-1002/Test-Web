import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="簡易數據儀表板", layout="wide")
st.title("📊 隨機數據視覺化儀表板")

# 在左側邊欄建立控制項
with st.sidebar:
    st.header("參數設定")
    rows = st.slider("資料筆數", min_value=10, max_value=100, value=30)
    chart_type = st.selectbox("選擇圖表類型", ["折線圖", "長條圖"])

# 產生隨機數據
df = pd.DataFrame(
    np.random.randn(rows, 3), columns=["產品 A", "產品 B", "產品 C"]
)

# 依照選擇顯示不同圖表
if chart_type == "折線圖":
    st.line_chart(df)
else:
    st.bar_chart(df)

# 顯示原始資料表
with st.expander("點此查看原始數據"):
    st.dataframe(df)
