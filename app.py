# import streamlit as st
# import pandas as pd
# import joblib
#
# # Page Configuration
# st.set_page_config(
#     page_title="Supermarket Sales Predictor",
#     page_icon="📊",
#     layout="wide"
# )
#
# # Load Model
# model = joblib.load("sales_prediction_model.pkl")
#
# # Title Section
# st.title("📊 Supermarket Sales Prediction System")
# st.markdown("### AI-Powered Sales Forecasting Tool")
# st.markdown("---")
#
# # Sidebar for Inputs
# st.sidebar.header("🛒 Enter Transaction Details")
#
# unit_price = st.sidebar.number_input(
#     "Unit Price",
#     min_value=0.0,
#     format="%.2f"
# )
#
# quantity = st.sidebar.number_input(
#     "Quantity",
#     min_value=1,
#     step=1
# )
#
# hour = st.sidebar.slider(
#     "Hour of Purchase",
#     0, 23, 12
# )
#
# # Main Layout Columns
# col1, col2 = st.columns(2)
#
# with col1:
#     st.subheader("📌 Input Summary")
#     st.write(f"**Unit Price:** ${unit_price}")
#     st.write(f"**Quantity:** {quantity}")
#     st.write(f"**Hour:** {hour}:00")
#
# with col2:
#     st.subheader("💰 Estimated Sales")
#
#     if st.button("🔍 Predict Sales"):
#         input_data = pd.DataFrame({
#             "Unit price": [unit_price],
#             "Quantity": [quantity],
#             "Hour": [hour]
#         })
#
#         prediction = model.predict(input_data)
#
#         st.metric(
#             label="Predicted Sales",
#             value=f"${prediction[0]:,.2f}"
#         )
#
# st.markdown("---")
#
# # Footer
# st.markdown(
#     """
#     <center>
#     Developed for Business Intelligence & Machine Learning Deployment Project 🚀
#     </center>
#     """,
#     unsafe_allow_html=True
# )



# SECOND
#
#
# import streamlit as st
# import pandas as pd
# import joblib
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# # -------------------- Page Config --------------------
# st.set_page_config(
#     page_title="Supermarket Sales Dashboard",
#     page_icon="🛒",
#     layout="wide"
# )
#
# # -------------------- Load Model --------------------
# model = joblib.load("sales_prediction_model.pkl")
#
# # -------------------- Header --------------------
# st.title("🛒 Supermarket Sales Prediction Dashboard")
# st.markdown("### AI-powered forecasting tool for smarter business decisions")
# st.markdown("---")
#
# # -------------------- Sidebar Inputs --------------------
# st.sidebar.header("📥 Transaction Details")
#
# unit_price = st.sidebar.number_input("Unit Price", min_value=0.0, value=10.0, step=0.01)
# quantity = st.sidebar.number_input("Quantity Purchased", min_value=1, value=1)
# hour = st.sidebar.slider("Hour of Purchase", 0, 23, 12)
#
# st.sidebar.markdown("---")
# st.sidebar.markdown("Developed by ABBA DIKKO")
#
# # -------------------- Predict Button --------------------
# if st.sidebar.button("Predict Sales"):
#     input_data = pd.DataFrame({
#         "Unit price": [unit_price],
#         "Quantity": [quantity],
#         "Hour": [hour]
#     })
#
#     prediction = model.predict(input_data)
#
#     # -------------------- Display Prediction --------------------
#     st.success(f"💰 Predicted Total Sales: ${prediction[0]:,.2f}")
#
#     # -------------------- Input Summary --------------------
#     st.subheader("📌 Transaction Summary")
#     st.table(input_data.T.rename(columns={0: "Value"}))
#
# # -------------------- Add Charts --------------------
# st.subheader("📊 Sales Distribution (Historical Data)")
# try:
#     df = pd.read_csv("supermarket_sales.csv")  # optional: upload your dataset
#     df["Hour"] = pd.to_datetime(df["Time"]).dt.hour
#
#     # Sales Distribution Histogram
#     fig1, ax1 = plt.subplots(figsize=(8, 4))
#     sns.histplot(df["Sales"], bins=20, kde=True, color="#4CAF50", ax=ax1)
#     ax1.set_title("Distribution of Sales")
#     ax1.set_xlabel("Sales")
#     ax1.set_ylabel("Count")
#     st.pyplot(fig1)
#
#     # Hourly Sales Trend
#     fig2, ax2 = plt.subplots(figsize=(8, 4))
#     df.groupby("Hour")["Sales"].mean().plot(kind="bar", color="#2196F3", ax=ax2)
#     ax2.set_title("Average Sales by Hour")
#     ax2.set_xlabel("Hour of Day")
#     ax2.set_ylabel("Average Sales")
#     st.pyplot(fig2)
#
# except FileNotFoundError:
#     st.warning("Historical sales dataset not found. Upload 'supermarket_sales.csv' in app folder to see charts.")
#
# # -------------------- Footer --------------------
# st.markdown("---")
# st.markdown(
#     "<center>🚀 Developed for Supermarket Sales Prediction Project | Professional Dashboard UI</center>",
#     unsafe_allow_html=True
# )


import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# import base64
# import streamlit as st
#
# # -------------------- Set Background --------------------
# def set_background(image_file):
#     with open(image_file, "rb") as f:
#         encoded = base64.b64encode(f.read()).decode()
#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/jpeg;base64,{encoded}");
#             background-size: cover;
#             background-position: center;
#             background-attachment: fixed;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )
#
# # Apply the background
# set_background("master.jpeg")


# -------------------- Page Config --------------------
st.set_page_config(
    page_title="Supermarket Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)

# -------------------- Load Model --------------------
model = joblib.load("sales_prediction_model.pkl")

# -------------------- Header --------------------
st.title("🛒 Sales Prediction Dashboard")
st.markdown("### AI-powered forecasting tool for smarter business decisions")
st.markdown("---")

# -------------------- Sidebar --------------------
st.sidebar.header("📥 Transaction Input")

# Single transaction inputs
st.sidebar.subheader("Single Transaction")
unit_price = st.sidebar.number_input("Unit Price", min_value=0.0, value=10.0, step=0.01)
quantity = st.sidebar.number_input("Quantity", min_value=1, value=1)
hour = st.sidebar.slider("Hour of Purchase", 0, 23, 12)

st.sidebar.markdown("---")
st.sidebar.subheader("Batch Upload")
uploaded_file = st.sidebar.file_uploader("Upload CSV for multiple transactions", type=["csv"])

st.sidebar.markdown("---")
st.sidebar.markdown("🚀 ABBA DIKKO")

# -------------------- PREDICTION LOGIC --------------------
st.subheader("💰 Predicted Sales")

if uploaded_file:
    # Batch prediction
    df_batch = pd.read_csv(uploaded_file)
    if "Unit price" in df_batch.columns and "Quantity" in df_batch.columns and "Hour" in df_batch.columns:
        predictions = model.predict(df_batch[["Unit price", "Quantity", "Hour"]])
        df_batch["Predicted Sales"] = predictions
        st.success("✅ Batch predictions completed!")

        # Show first 10 rows
        st.dataframe(df_batch.head(10))

        # Download batch results
        csv = df_batch.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Batch Predictions CSV",
            data=csv,
            file_name="batch_sales_predictions.csv",
            mime="text/csv"
        )
    else:
        st.error("CSV must include columns: 'Unit price', 'Quantity', 'Hour'")

else:
    # Single transaction prediction
    if st.sidebar.button("Predict Single Transaction"):
        input_data = pd.DataFrame({
            "Unit price": [unit_price],
            "Quantity": [quantity],
            "Hour": [hour]
        })
        prediction = model.predict(input_data)
        st.metric("Predicted Sales", f"${prediction[0]:,.2f}")

        # Input summary table
        st.subheader("📌 Transaction Summary")
        st.table(input_data.T.rename(columns={0: "Value"}))

        # Download single prediction
        input_data["Predicted Sales"] = prediction
        csv = input_data.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Prediction CSV",
            data=csv,
            file_name="sales_prediction.csv",
            mime="text/csv"
        )

# -------------------- INTERACTIVE CHARTS --------------------
st.subheader("📊 Historical Sales Analysis (Interactive)")

try:
    df_hist = pd.read_csv("supermarket_sales.csv")
    df_hist["Hour"] = pd.to_datetime(df_hist["Time"]).dt.hour

    # Sales Distribution
    fig1 = px.histogram(
        df_hist,
        x="Sales",
        nbins=20,
        title="Distribution of Sales",
        color_discrete_sequence=["#4CAF50"],
        marginal="box"
    )
    st.plotly_chart(fig1, use_container_width=True)

    # Average Sales by Hour
    hourly_sales = df_hist.groupby("Hour")["Sales"].mean().reset_index()
    fig2 = px.bar(
        hourly_sales,
        x="Hour",
        y="Sales",
        title="Average Sales by Hour",
        color="Sales",
        color_continuous_scale="Blues"
    )
    st.plotly_chart(fig2, use_container_width=True)

    # Sales by Product Line
    if "Product line" in df_hist.columns:
        fig3 = px.box(
            df_hist,
            x="Product line",
            y="Sales",
            color="Product line",
            title="Sales Distribution by Product Line",
            points="all"
        )
        st.plotly_chart(fig3, use_container_width=True)

except FileNotFoundError:
    st.warning("Historical sales dataset not found. Upload 'supermarket_sales.csv' to see charts.")

# -------------------- Footer --------------------
st.markdown("---")
st.markdown(
    "<center>🚀 Professional Dashboard | Supermarket Sales Prediction Project</center>",
    unsafe_allow_html=True
)
