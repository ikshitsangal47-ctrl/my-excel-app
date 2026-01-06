import streamlit as st
import pandas as pd

st.set_page_config(page_title="Bhai Ka Excel Viewer", layout="wide")

st.title("📊 Excel Data Dashboard")
st.write("Bhai, apni Excel ya CSV file yahan upload karo aur jaadu dekho!")

# File Uploader
uploaded_file = st.file_uploader("Excel file choose karo", type=['xlsx', 'csv'])

if uploaded_file is not None:
    # Data read karna
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # 1. Poora Data Dikhana
        st.subheader("📁 Aapka Raw Data")
        st.dataframe(df) # Ye interactive table dikhayega

        # 2. Statistics (Calculations)
        st.subheader("🔢 Data ki Summary")
        st.write(df.describe())

        # 3. Graph Banana (Automatic)
        st.subheader("📈 Quick Chart")
        numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
        
        if numeric_columns:
            column_to_plot = st.selectbox("Kaunse column ka graph dekhna hai?", numeric_columns)
            st.line_chart(df[column_to_plot])
        else:
            st.warning("Bhai, is file mein koi number wala column nahi mila graph banane ke liye.")

    except Exception as e:
        st.error(f"Error: {e}")
else:
    st.info("👆 Upar button par click karke koi bhi Excel file upload karo.")