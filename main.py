import pandas as pd
import streamlit as st

st.set_page_config(page_title="Supermarket Profit Finder", page_icon="🛒")

st.title("🛒 Supermarket Profit Analyzer")
st.write("Upload your sales spreadsheet to find the product with the maximum profit.")

uploaded_file = st.file_uploader("Upload Sales File", type=["csv", "xlsx"])

if uploaded_file is not None:
    try:
        # Read uploaded CSV or Excel file
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # Calculate profit
        df["total_cost"] = df["cost_price_per_unit"] * df["quantity_sold"]
        df["total_profit"] = df["total_sale"] - df["total_cost"]

        # Locate the top profit product
        max_row = df.loc[df["total_profit"].idxmax()]

        # Display results
        st.success("Analysis Complete!")
        col1, col2 = st.columns(2)
        col1.metric("Top Product", str(max_row["product_name"]))
        col2.metric("Max Profit", f"${max_row['total_profit']:,.2f}")

        st.subheader("Details")
        st.write(f"**Total Revenue:** ${max_row['total_sale']:,.2f}")
        st.write(f"**Units Sold:** {max_row['quantity_sold']}")

        with st.expander("View Full Sales Table"):
            st.dataframe(df)

    except Exception as e:
        st.error(
            "Please check that your file includes these exact column names: "
            "product_name, total_sale, cost_price_per_unit, quantity_sold"
        )