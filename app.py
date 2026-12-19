import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---------------- SMARTBIZ CHART THEME ----------------

import plotly.io as pio

pio.templates["smartbiz"] = pio.templates["plotly_dark"]

pio.templates["smartbiz"].update(
    layout={
        "paper_bgcolor": "#0e1726",
        "plot_bgcolor": "#1c2b40",
        "font": {
            "family": "Arial",
            "color": "#e8f1ff",
            "size": 13
        },
        "title": {
            "font": {
                "size": 20,
                "color": "#22d3ee"
            }
        },
        "xaxis": {
            "gridcolor": "#34465e",
            "zerolinecolor": "#34465e"
        },
        "yaxis": {
            "gridcolor": "#34465e",
            "zerolinecolor": "#34465e"
        },
        "margin": {
            "l": 40,
            "r": 25,
            "t": 60,
            "b": 40
        }
    }
)

pio.templates.default = "smartbiz"
# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="SmartBiz | Business Intelligence",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD DATA ----------------

DATA_PATH = Path(__file__).parent / "Dataset" / "SmartBiz_Business_Data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    return df

data = load_data()

# ---------------- CUSTOM STYLE ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0e1726;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #1c2b40;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #34465e;
}
[data-testid="stMetricLabel"] {
    color: #a9bdd5;
}
[data-testid="stMetricValue"] {
    color: #ffffff;
}
h1, h2, h3 {
    color: #e8f1ff;
font-weight: 700;
    letter-spacing: 0.3px;
}

h2 {
    border-bottom: 1px solid #34465e;
    padding-bottom: 10px;
    margin-top: 30px;
    margin-bottom: 20px;
}
/* Enhanced KPI Cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1c2b40, #243b55);
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #2563eb;
    box-shadow: 0 4px 15px rgba(37, 99, 235, 0.15);
    transition: 0.3s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #22d3ee;
    box-shadow: 0 5px 20px rgba(34, 211, 238, 0.25);
}
/* Dashboard Section Spacing */
div[data-testid="stVerticalBlock"] > div {
    gap: 1rem;
}

hr {
    border-color: #34465e;
    margin: 25px 0;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111f33 0%, #172b45 100%) !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #e8f1ff !important;
}
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #0891b2, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    padding: 10px 20px !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border: 1px solid #22d3ee !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div style="padding: 10px 0 25px 0;">
    <h1 style="font-size: 42px; font-weight: 800; color: #ffffff; margin-bottom: 5px;">
        SMART<span style="color: #22d3ee;">BIZ</span>
    </h1>
    <p style="font-size: 17px; color: #a9bdd5; margin-top: 0;">
        Business Intelligence & Decision Support System
    </p>
    <p style="font-size: 13px; color: #64748b;">
        Transforming Business Data into Smarter Decisions
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR FILTERS ----------------
# ---------------- PROFESSIONAL SIDEBAR ----------------

st.sidebar.markdown("""
<div style="padding: 12px 0 22px 0; text-align: center;">
    <h1 style="font-size: 30px; font-weight: 800; margin-bottom: 3px; color: #ffffff;">
        SMART<span style="color: #22d3ee;">BIZ</span>
    </h1>
    <p style="font-size: 12px; color: #94a3b8; margin: 0;">
        BUSINESS INTELLIGENCE
    </p>
    <p style="font-size: 11px; color: #64748b; margin-top: 5px;">
        Smarter Business Decisions
    </p>
</div>
<hr style="border: 1px solid #34465e; margin-bottom: 22px;">
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<h3 style="color: #22d3ee; font-size: 16px;">
    📅 DATE RANGE
</h3>
""", unsafe_allow_html=True)

min_date = data["Order_Date"].min().date()
max_date = data["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<h3 style="color: #22d3ee; font-size: 16px;">
    🌍 BUSINESS FILTERS
</h3>
""", unsafe_allow_html=True)

regions = st.sidebar.multiselect(
    "🌍 Select Region",
    sorted(data["Region"].dropna().unique()),
    default=sorted(data["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "📦 Select Category",
    sorted(data["Category"].dropna().unique()),
    default=sorted(data["Category"].dropna().unique())
)

statuses = st.sidebar.multiselect(
    "📋 Select Order Status",
    sorted(data["Order_Status"].dropna().unique()),
    default=sorted(data["Order_Status"].dropna().unique())
)

st.sidebar.markdown("---")

if st.sidebar.button("↻ Reset All Filters", use_container_width=True):
    st.rerun()

st.sidebar.markdown("""
<div style="padding-top: 25px; text-align: center;">
    <p style="color: #22d3ee; font-size: 12px; font-weight: bold;">
        SMARTBIZ ANALYTICS
    </p>
    <p style="color: #64748b; font-size: 11px;">
        Business Decision Support System
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- APPLY FILTERS ----------------

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_data = data[
    (data["Region"].isin(regions)) &
    (data["Category"].isin(categories)) &
    (data["Order_Status"].isin(statuses)) &
    (data["Order_Date"].dt.date >= start_date) &
    (data["Order_Date"].dt.date <= end_date)
].copy()

filtered_data = data[
    (data["Region"].isin(regions)) &
    (data["Category"].isin(categories)) &
    (data["Order_Status"].isin(statuses))
].copy()

# ---------------- DELIVERED DATA ----------------

delivered = filtered_data[
    filtered_data["Order_Status"] == "Delivered"
].copy()

# ---------------- KPI SECTION ----------------

total_revenue = delivered["Revenue"].sum()
total_profit = delivered["Profit"].sum()
total_orders = len(filtered_data)
total_customers = filtered_data["Customer_ID"].nunique()

average_order_value = (
    total_revenue / len(delivered)
    if len(delivered) > 0 else 0
)

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0 else 0
)

st.header("📊 Business Overview")

# First Row
c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        label="💰 Total Revenue",
        value=f"₹{total_revenue:,.0f}"
    )

with c2:
    st.metric(
        label="📈 Total Profit",
        value=f"₹{total_profit:,.0f}"
    )

with c3:
    st.metric(
        label="📦 Total Orders",
        value=f"{total_orders:,}"
    )

# Second Row
c4, c5, c6 = st.columns(3)

with c4:
    st.metric(
        label="👥 Total Customers",
        value=f"{total_customers:,}"
    )

with c5:
    st.metric(
        label="🛒 Average Order Value",
        value=f"₹{average_order_value:,.0f}"
    )

with c6:
    st.metric(
        label="🎯 Profit Margin",
        value=f"{profit_margin:.2f}%"
    )

st.divider()

# ---------------- SALES & REGIONAL PERFORMANCE ----------------

col1, col2 = st.columns(2, gap="large")

with col1:

    st.header("Sales Performance")

    if not delivered.empty:

        monthly = (
            delivered.groupby(delivered["Order_Date"].dt.to_period("M"))
            .agg(
                Revenue=("Revenue", "sum"),
                Profit=("Profit", "sum")
            )
            .reset_index()
        )

        monthly["Month"] = monthly["Order_Date"].astype(str)

        fig = px.line(
            monthly,
            x="Month",
            y=["Revenue", "Profit"],
            markers=True,
            title="Monthly Revenue and Profit",
            template="smartbiz",
        )

        fig.update_layout(
            paper_bgcolor="#0e1726",
            plot_bgcolor="#1c2b40",
            font=dict(color="#e8f1ff"),
            title_font=dict(color="#22d3ee")
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No delivered orders available for the selected filters.")


with col2:

    st.header("Regional Performance")

    if not delivered.empty:

        region_data = (
            delivered.groupby("Region")
            .agg(
                Revenue=("Revenue", "sum"),
                Profit=("Profit", "sum")
            )
            .reset_index()
        )

        fig = px.bar(
            region_data,
            x="Region",
            y="Revenue",
            color="Profit",
            title="Revenue by Region",
            template="smartbiz",
        )

        fig.update_layout(
            paper_bgcolor="#0e1726",
            plot_bgcolor="#1c2b40",
            font=dict(color="#e8f1ff"),
            title_font=dict(color="#22d3ee")
        )

        st.plotly_chart(fig, use_container_width=True)

# ---------------- PRODUCT & ORDER ANALYSIS ----------------

col1, col2 = st.columns(2, gap="large")

with col1:

    st.header("Product Performance")

    if not delivered.empty:

        product_data = (
            delivered.groupby("Product")
            .agg(
                Revenue=("Revenue", "sum"),
                Profit=("Profit", "sum"),
                Quantity=("Quantity", "sum")
            )
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        fig = px.bar(
            product_data,
            x="Product",
            y="Revenue",
            color="Profit",
            title="Product-wise Revenue",
            template="smartbiz",
            color_continuous_scale=["#164e63", "#0891b2", "#22d3ee"]
        )

        fig.update_layout(
            paper_bgcolor="#0e1726",
            plot_bgcolor="#1c2b40",
            font=dict(color="#e8f1ff", family="Arial"),
            title_font=dict(color="#22d3ee", size=20),
            xaxis=dict(color="#a9bdd5", gridcolor="#34465e"),
            yaxis=dict(color="#a9bdd5", gridcolor="#34465e"),
            coloraxis_colorbar=dict(tickfont=dict(color="#e8f1ff"))
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Product Performance Table")
        st.dataframe(product_data, use_container_width=True, hide_index=True)

    else:
        st.info("No delivered orders available.")


with col2:

    st.header("Order Status Analysis")

    status_data = (
        filtered_data["Order_Status"]
        .value_counts()
        .reset_index()
    )

    status_data.columns = ["Order Status", "Orders"]

    fig = px.pie(
        status_data,
        names="Order Status",
        values="Orders",
        hole=0.55,
        title="Order Distribution",
        template="smartbiz",
    )

    fig.update_layout(
        paper_bgcolor="#0e1726",
        plot_bgcolor="#1c2b40",
        font=dict(color="#e8f1ff"),
        title_font=dict(color="#22d3ee")
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- CUSTOMER ANALYSIS ----------------

st.header("Customer Insights")

if not delivered.empty:

    customer_data = (
        delivered.groupby("Customer_ID")
        .agg(
            Revenue=("Revenue", "sum"),
            Orders=("Order_ID", "count")
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
        .head(10)
    )

    customer_data["Customer_ID"] = (
        customer_data["Customer_ID"].astype(str)
    )

    fig = px.bar(
        customer_data.sort_values("Revenue"),
        x="Revenue",
        y="Customer_ID",
        orientation="h",
        title="Top 10 Customers by Revenue",
        text_auto=".2s",
        template="smartbiz",
    )

    fig.update_layout(
        height=500,
        yaxis_title="Customer ID",
        xaxis_title="Revenue",
        showlegend=False,
        paper_bgcolor="#0e1726",
        plot_bgcolor="#1c2b40",
        font=dict(color="#e8f1ff"),
        title_font=dict(color="#22d3ee")
    )

    st.plotly_chart(fig, use_container_width=True)
# ---------------- REVENUE FORECAST ----------------

from sklearn.ensemble import RandomForestRegressor

st.divider()
st.header("📈 30-Day Revenue Forecast")

@st.cache_data
def generate_forecast(df):

    daily_sales = (
        df.groupby("Order_Date")["Revenue"]
        .sum()
        .sort_index()
        .asfreq("D", fill_value=0)
    )

    forecast_data = pd.DataFrame({
        "Revenue": daily_sales
    })

    forecast_data["Day"] = forecast_data.index.day
    forecast_data["Month"] = forecast_data.index.month
    forecast_data["Weekday"] = forecast_data.index.dayofweek
    forecast_data["Lag_1"] = forecast_data["Revenue"].shift(1)
    forecast_data["Lag_7"] = forecast_data["Revenue"].shift(7)
    forecast_data["Rolling_7"] = (
        forecast_data["Revenue"].shift(1).rolling(7).mean()
    )

    forecast_data = forecast_data.dropna()

    features = [
        "Day", "Month", "Weekday",
        "Lag_1", "Lag_7", "Rolling_7"
    ]

    X = forecast_data[features]
    y = forecast_data["Revenue"]

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(X, y)

    history = daily_sales.copy()
    predictions = []

    for _ in range(30):

        next_date = history.index[-1] + pd.Timedelta(days=1)

        row = pd.DataFrame([{
            "Day": next_date.day,
            "Month": next_date.month,
            "Weekday": next_date.dayofweek,
            "Lag_1": history.iloc[-1],
            "Lag_7": history.iloc[-7],
            "Rolling_7": history.iloc[-7:].mean()
        }])

        predicted = max(0, model.predict(row[features])[0])

        predictions.append({
            "Date": next_date,
            "Predicted Revenue": predicted
        })

        history.loc[next_date] = predicted

    return pd.DataFrame(predictions)


if not delivered.empty:

    forecast_result = generate_forecast(delivered)

    fig = px.line(
        forecast_result,
        x="Date",
        y="Predicted Revenue",
        markers=True,
        title="Predicted Daily Revenue – Next 30 Days",
        template="smartbiz",
    )

    fig.update_layout(height=450)
    fig.update_layout(
        paper_bgcolor="#0e1726",
        plot_bgcolor="#1c2b40",
        font=dict(color="#e8f1ff"),
        title_font=dict(color="#22d3ee")
    )

    st.plotly_chart(fig, use_container_width=True)

    predicted_total = forecast_result["Predicted Revenue"].sum()

    st.metric(
        "Expected Revenue – Next 30 Days",
        f"₹{predicted_total:,.2f}"
    )

    st.caption(
        "Forecast generated using Random Forest. "
        "These are model-based estimates, not guaranteed revenue."
    )

else:
    st.info("No delivered sales data available for forecasting.")

# ---------------- FORECAST & RECOMMENDATIONS ----------------

from sklearn.ensemble import RandomForestRegressor

col1, col2 = st.columns(2, gap="large")

# ================= LEFT: REVENUE FORECAST =================

with col1:

    st.header("📈 30-Day Revenue Forecast")

    @st.cache_data
    def generate_forecast(df):

        daily_sales = (
            df.groupby("Order_Date")["Revenue"]
            .sum()
            .sort_index()
            .asfreq("D", fill_value=0)
        )

        forecast_data = pd.DataFrame({"Revenue": daily_sales})

        forecast_data["Day"] = forecast_data.index.day
        forecast_data["Month"] = forecast_data.index.month
        forecast_data["Weekday"] = forecast_data.index.dayofweek
        forecast_data["Lag_1"] = forecast_data["Revenue"].shift(1)
        forecast_data["Lag_7"] = forecast_data["Revenue"].shift(7)
        forecast_data["Rolling_7"] = (
            forecast_data["Revenue"].shift(1).rolling(7).mean()
        )

        forecast_data = forecast_data.dropna()

        features = [
            "Day", "Month", "Weekday",
            "Lag_1", "Lag_7", "Rolling_7"
        ]

        X = forecast_data[features]
        y = forecast_data["Revenue"]

        model = RandomForestRegressor(
            n_estimators=200,
            random_state=42
        )

        model.fit(X, y)

        history = daily_sales.copy()
        predictions = []

        for _ in range(30):

            next_date = history.index[-1] + pd.Timedelta(days=1)

            row = pd.DataFrame([{
                "Day": next_date.day,
                "Month": next_date.month,
                "Weekday": next_date.dayofweek,
                "Lag_1": history.iloc[-1],
                "Lag_7": history.iloc[-7],
                "Rolling_7": history.iloc[-7:].mean()
            }])

            predicted = max(0, model.predict(row[features])[0])

            predictions.append({
                "Date": next_date,
                "Predicted Revenue": predicted
            })

            history.loc[next_date] = predicted

        return pd.DataFrame(predictions)

    if not delivered.empty:

        forecast_result = generate_forecast(delivered)

        fig = px.line(
            forecast_result,
            x="Date",
            y="Predicted Revenue",
            markers=True,
            title="Predicted Daily Revenue – Next 30 Days",
            template="smartbiz",
        )

        fig.update_layout(
            height=450,
            paper_bgcolor="#0e1726",
            plot_bgcolor="#1c2b40",
            font=dict(color="#e8f1ff"),
            title_font=dict(color="#22d3ee")
        )

        st.plotly_chart(fig, use_container_width=True)

        predicted_total = forecast_result["Predicted Revenue"].sum()

        st.metric(
            "Expected Revenue – Next 30 Days",
            f"₹{predicted_total:,.2f}"
        )

        st.caption(
            "Random Forest model-based estimate. "
            "Actual revenue may differ."
        )

    else:
        st.info("No delivered sales data available for forecasting.")


# ================= RIGHT: BUSINESS RECOMMENDATIONS =================

with col2:

    st.header("💡 Business Recommendations")

    recommendations = []

    product_performance = (
        delivered.groupby("Product")
        .agg(Profit=("Profit", "sum"))
        .reset_index()
    )

    if not product_performance.empty:

        lowest_product = product_performance.loc[
            product_performance["Profit"].idxmin()
        ]

        recommendations.append({
            "Priority": "High",
            "Area": "Product Performance",
            "Finding": f"{lowest_product['Product']} has the lowest profit.",
            "Action": "Review pricing, product costs and discounts."
        })

    region_performance = (
        delivered.groupby("Region")
        .agg(Revenue=("Revenue", "sum"))
        .reset_index()
    )

    if not region_performance.empty:

        lowest_region = region_performance.loc[
            region_performance["Revenue"].idxmin()
        ]

        recommendations.append({
            "Priority": "Medium",
            "Area": "Regional Performance",
            "Finding": f"{lowest_region['Region']} has the lowest revenue.",
            "Action": "Review regional demand and marketing."
        })

    returned_orders = filtered_data[
        filtered_data["Order_Status"] == "Returned"
    ]

    return_rate = (
        len(returned_orders) / len(filtered_data) * 100
        if len(filtered_data) > 0 else 0
    )

    if return_rate > 15:

        recommendations.append({
            "Priority": "High",
            "Area": "Order Returns",
            "Finding": f"Return rate is {return_rate:.1f}%.",
            "Action": "Investigate product quality and feedback."
        })

    if not recommendations:

        recommendations.append({
            "Priority": "Low",
            "Area": "General",
            "Finding": "No major issues identified.",
            "Action": "Continue monitoring business performance."
        })

    recommendation_df = pd.DataFrame(recommendations)

    st.dataframe(
        recommendation_df,
        use_container_width=True,
        hide_index=True
    )


# ================= BUSINESS ASSISTANT =================

st.divider()

st.header("🤖 SmartBiz Business Assistant")

st.markdown(
    "Ask questions about your business data and get instant insights."
)

question = st.text_input(
    "Enter your business question",
    placeholder="Example: Which product generates the highest profit?",
    key="smartbiz_question"
)

if st.button("🔍 Ask SmartBiz", use_container_width=False):

    q = question.lower().strip()

    if not q:
        st.warning("Please enter a question first.")

    elif "product" in q and "profit" in q and not delivered.empty:

        best = delivered.groupby("Product")["Profit"].sum().idxmax()
        value = delivered.groupby("Product")["Profit"].sum().max()

        st.success(
            f"{best} generates the highest profit of ₹{value:,.2f}."
        )

    elif "product" in q and "revenue" in q and not delivered.empty:

        best = delivered.groupby("Product")["Revenue"].sum().idxmax()
        value = delivered.groupby("Product")["Revenue"].sum().max()

        st.success(
            f"{best} generates the highest revenue of ₹{value:,.2f}."
        )

    elif "region" in q and not delivered.empty:

        best = delivered.groupby("Region")["Revenue"].sum().idxmax()
        value = delivered.groupby("Region")["Revenue"].sum().max()

        st.success(
            f"{best} is the top-performing region with revenue of ₹{value:,.2f}."
        )

    elif "customer" in q:

        st.success(f"Total unique customers: {total_customers:,}.")

    elif "return" in q:

        count = (filtered_data["Order_Status"] == "Returned").sum()
        st.success(f"Total returned orders: {count:,}.")

    elif "cancel" in q:

        count = (filtered_data["Order_Status"] == "Cancelled").sum()
        st.success(f"Total cancelled orders: {count:,}.")

    elif "profit" in q:

        st.success(f"Total business profit: ₹{total_profit:,.2f}.")

    elif "revenue" in q:

        st.success(f"Total business revenue: ₹{total_revenue:,.2f}.")

    else:

        st.info(
            "Try asking about revenue, profit, products, "
            "regions, customers, returns or cancellations."
        )


# ================= DOWNLOAD REPORTS =================

st.divider()

st.header("📥 Download Business Reports")

col1, col2 = st.columns(2)

with col1:

    csv_data = filtered_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv_data,
        file_name="SmartBiz_Business_Report.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:

    import io

    excel_buffer = io.BytesIO()

    with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:

        filtered_data.to_excel(
            writer,
            sheet_name="Business Data",
            index=False
        )

        if not delivered.empty:

            delivered.to_excel(
                writer,
                sheet_name="Delivered Orders",
                index=False
            )

    st.download_button(
        label="⬇️ Download Excel Report",
        data=excel_buffer.getvalue(),
        file_name="SmartBiz_Business_Report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )


# ================= DATA PREVIEW =================

with st.expander("📂 View Business Dataset"):

    st.dataframe(
        filtered_data,
        use_container_width=True
    )


# ================= FOOTER =================

st.divider()

st.markdown("""
<div style="text-align: center; padding: 20px 0; color: #94a3b8;">
    <h4 style="color: #22d3ee; margin-bottom: 5px;">SMARTBIZ</h4>
    <p style="font-size: 13px;">
        Business Intelligence & Decision Support System
    </p>
    <p style="font-size: 11px;">
        Transforming Business Data into Smarter Decisions
    </p>
</div>
""", unsafe_allow_html=True)

