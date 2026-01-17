import os
import mysql.connector
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
HOST = os.getenv("HOST")
USER = os.getenv("USER")
PASS = os.getenv("PASS")
DB = os.getenv("DATABASE")

st.set_page_config(page_title="Amazon India Analytics", layout="wide", page_icon="📦")


@st.cache_data
def load_data():
    conn = mysql.connector.connect(host=HOST, user=USER, password=PASS, database=DB)
    q = """
        SELECT OrderDate, OrderYear, OrderMonth, OrderQuarter, Category, SubCategory, 
               Brand, FinalAmount, Quantity, IsPrimeMember, PaymentMethod, 
               CustomerCity, CustomerState, CustomerTier, DeliveryDays, ReturnStatus,
               CurrentStock, Supplier, SupplierDelay, ProfitMarginPercent, 
               SentimentScore, ChurnRisk, TargetRevenue, ProductRating, CustomerRating,
               DeliveryType, IsFestivalSale, FestivalName, TotalDemand
        FROM amazon_data_2015_to_2025
    """
    df = pd.read_sql(q, conn)
    conn.close()
    return df


df = load_data()

# Sidebar Navigation
st.sidebar.markdown("# 🛒 Amazon India")
st.sidebar.markdown("### Sales Analytics 2015-2025")
page = st.sidebar.radio(
    "Navigate to:",
    [
        "📊 Executive & Financial Overview",
        "📦 Product, Brand & Inventory",
        "🚚 Operations & Predictive Insights",
        "👥 Customer Analytics",
    ],
)

# Common Filters
st.sidebar.markdown("---")
st.sidebar.markdown("### Filters")
years = sorted(df["OrderYear"].dropna().unique().tolist())
cats = sorted(df["Category"].dropna().unique().tolist())
sel_years = st.sidebar.multiselect(
    "Year", years, default=years[-3:] if len(years) >= 3 else years
)
sel_cats = st.sidebar.multiselect(
    "Category", cats, default=cats[:3] if len(cats) >= 3 else cats
)

# Filter data
f = df.copy()
if sel_years:
    f = f[f["OrderYear"].isin(sel_years)]
if sel_cats:
    f = f[f["Category"].isin(sel_cats)]

# ===========================
# Page 1: Executive Dashboard
# ===========================
if page == "📊 Executive & Financial Overview":
    st.markdown("# EXECUTIVE & FINANCIAL OVERVIEW")
    st.markdown("---")

    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    total_revenue = f["FinalAmount"].sum()
    avg_order_value = f["FinalAmount"].mean()
    total_transactions = len(f)
    active_customers = f["CustomerCity"].nunique()

    col1.metric("💰 Total Revenue", f"₹ {total_revenue / 1e9:.2f}bn")
    col2.metric("📊 Avg Order Value", f"₹ {avg_order_value / 1000:.2f}K")
    col3.metric("📈 Transactions", f"{total_transactions / 1e6:.2f}M")
    col4.metric("👥 Active Customers", f"{active_customers / 1000:.0f}K")

    st.markdown("---")

    # Sales by Year & Category Revenue
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Sales by Year")
        yearly = f.groupby("OrderYear", as_index=False)["FinalAmount"].sum()
        yearly["FinalAmountBn"] = yearly["FinalAmount"] / 1e9
        fig = px.bar(
            yearly,
            x="OrderYear",
            y="FinalAmountBn",
            text=yearly["FinalAmountBn"].apply(lambda x: f"₹ {x:.2f}bn"),
            labels={"FinalAmountBn": "Revenue (Billion ₹)", "OrderYear": "Year"},
        )
        fig.update_traces(marker_color="rgb(158,1,66)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Category-wise Revenue")
        cat_rev = (
            f.groupby("Category", as_index=False)["FinalAmount"]
            .sum()
            .sort_values("FinalAmount", ascending=False)
        )
        cat_rev["FinalAmountBn"] = cat_rev["FinalAmount"] / 1e9
        fig = px.bar(
            cat_rev,
            x="Category",
            y="FinalAmountBn",
            text=cat_rev["FinalAmountBn"].apply(lambda x: f"₹ {x:.1f}bn"),
            labels={"FinalAmountBn": "Revenue (Billion ₹)", "Category": "Category"},
        )
        fig.update_traces(marker_color="rgb(213,94,162)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Profit Margin & Target vs Actual
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Profit Margin % by Category")
        profit = (
            f.groupby("Category")["ProfitMarginPercent"]
            .mean()
            .reset_index()
            .sort_values("ProfitMarginPercent", ascending=False)
        )
        fig = px.bar(
            profit,
            x="Category",
            y="ProfitMarginPercent",
            text=profit["ProfitMarginPercent"].apply(lambda x: f"{x:.1f}%"),
            labels={
                "ProfitMarginPercent": "Avg Profit Margin %",
                "Category": "Category",
            },
        )
        fig.update_traces(marker_color="rgb(94,79,162)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Total vs Target Revenue")
        target_actual = (
            f.groupby("OrderYear")
            .agg({"FinalAmount": "sum", "TargetRevenue": "first"})
            .reset_index()
        )
        target_actual["ActualBn"] = target_actual["FinalAmount"] / 1e9
        target_actual["TargetBn"] = target_actual["TargetRevenue"] / 1e9

        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x=target_actual["OrderYear"],
                y=target_actual["ActualBn"],
                name="Total Revenue",
                marker_color="rgb(0,168,150)",
            )
        )
        fig.add_trace(
            go.Bar(
                x=target_actual["OrderYear"],
                y=target_actual["TargetBn"],
                name="Target Revenue",
                marker_color="rgb(255,193,7)",
            )
        )
        fig.update_layout(
            barmode="group",
            height=400,
            yaxis_title="Revenue (Billion ₹)",
            xaxis_title="Year",
        )
        st.plotly_chart(fig, use_container_width=True)

    # Cost vs Revenue Comparison
    st.markdown("### Cost vs Revenue Comparison")
    cost_rev = (
        f.groupby("Category")
        .agg({"FinalAmount": "sum", "ProfitMarginPercent": "mean"})
        .reset_index()
    )
    cost_rev = cost_rev.sort_values("FinalAmount", ascending=False).head(6)
    cost_rev["FinalAmountBn"] = cost_rev["FinalAmount"] / 1e9

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=cost_rev["Category"],
            y=cost_rev["FinalAmountBn"],
            name="Revenue",
            marker_color="rgb(50,200,150)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=cost_rev["Category"],
            y=cost_rev["ProfitMarginPercent"],
            name="Profit Margin %",
            yaxis="y2",
            marker_color="rgb(0,176,246)",
            mode="lines+markers",
        )
    )
    fig.update_layout(
        yaxis=dict(title="Revenue (Billion ₹)"),
        yaxis2=dict(title="Profit Margin %", overlaying="y", side="right"),
        height=400,
        xaxis_title="Category",
    )
    st.plotly_chart(fig, use_container_width=True)


# ===========================
# Page 2: Product & Inventory
# ===========================
elif page == "📦 Product, Brand & Inventory":
    st.markdown("# PRODUCT, BRAND & INVENTORY")
    st.markdown("---")

    # Top Products & Brand Share & Ratings
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### Top Products by Revenue")
        top_brands = (
            f.groupby("Brand", as_index=False)["FinalAmount"]
            .sum()
            .sort_values("FinalAmount", ascending=False)
            .head(10)
        )
        top_brands["FinalAmountBn"] = top_brands["FinalAmount"] / 1e9
        fig = px.bar(
            top_brands,
            y="Brand",
            x="FinalAmountBn",
            orientation="h",
            text=top_brands["FinalAmountBn"].apply(lambda x: f"₹{x:.2f}bn"),
            labels={"FinalAmountBn": "Revenue (Bn ₹)", "Brand": "Brand"},
        )
        fig.update_traces(marker_color="rgb(213,62,79)", textposition="outside")
        fig.update_layout(
            showlegend=False, height=400, yaxis={"categoryorder": "total ascending"}
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Brand-wise Market Share")
        brand_share = (
            f.groupby("Brand", as_index=False)["FinalAmount"]
            .sum()
            .sort_values("FinalAmount", ascending=False)
            .head(8)
        )
        fig = px.pie(
            brand_share,
            names="Brand",
            values="FinalAmount",
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.RdBu,
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col3:
        st.markdown("### Product Ratings Distribution")
        rating_dist = (
            f["ProductRating"].dropna().value_counts().sort_index().reset_index()
        )
        rating_dist.columns = ["Rating", "Count"]
        rating_dist["CountK"] = rating_dist["Count"] / 1000
        fig = px.bar(
            rating_dist,
            x="Rating",
            y="CountK",
            text=rating_dist["CountK"].apply(lambda x: f"{x:.0f}K"),
            labels={"CountK": "Count (K)", "Rating": "Product Rating"},
        )
        fig.update_traces(marker_color="rgb(244,109,67)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Order Status & Sentiment & Profit Margin
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### Order Status Overview")
        status = f["ReturnStatus"].value_counts().reset_index()
        status.columns = ["Status", "Count"]
        status["CountM"] = status["Count"] / 1e6
        fig = px.bar(
            status,
            x="Status",
            y="CountM",
            text=status["CountM"].apply(lambda x: f"{x:.2f}M"),
            labels={"CountM": "Orders (M)", "Status": "Status"},
            color="Status",
            color_discrete_map={
                "Delivered": "green",
                "Returned": "red",
                "Cancelled": "orange",
            },
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Review Sentiment Score")
        avg_sentiment = f["SentimentScore"].mean()
        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=avg_sentiment,
                domain={"x": [0, 1], "y": [0, 1]},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "darkblue"},
                    "steps": [
                        {"range": [0, 50], "color": "lightgray"},
                        {"range": [50, 75], "color": "lightyellow"},
                        {"range": [75, 100], "color": "lightgreen"},
                    ],
                    "threshold": {
                        "line": {"color": "red", "width": 4},
                        "thickness": 0.75,
                        "value": 90,
                    },
                },
            )
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col3:
        st.markdown("### Product Profit Margin %")
        brand_profit = (
            f.groupby("Brand")["ProfitMarginPercent"]
            .mean()
            .reset_index()
            .sort_values("ProfitMarginPercent", ascending=False)
            .head(5)
        )
        fig = px.bar(
            brand_profit,
            x="Brand",
            y="ProfitMarginPercent",
            text=brand_profit["ProfitMarginPercent"].apply(lambda x: f"{x:.1f}%"),
            labels={"ProfitMarginPercent": "Profit Margin %", "Brand": "Brand"},
        )
        fig.update_traces(marker_color="rgb(50,136,189)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Demand vs Stock
    st.markdown("### Demand vs Stock Analysis")
    demand_stock = (
        f.groupby("Category")
        .agg({"TotalDemand": "sum", "CurrentStock": "sum"})
        .reset_index()
    )
    demand_stock["DemandK"] = demand_stock["TotalDemand"] / 1000
    demand_stock["StockK"] = demand_stock["CurrentStock"] / 1000

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=demand_stock["Category"],
            y=demand_stock["DemandK"],
            name="Total Demand",
            marker_color="rgb(255,127,14)",
        )
    )
    fig.add_trace(
        go.Bar(
            x=demand_stock["Category"],
            y=demand_stock["StockK"],
            name="Current Stock",
            marker_color="rgb(44,160,44)",
        )
    )
    fig.update_layout(
        barmode="group", height=400, yaxis_title="Quantity (K)", xaxis_title="Category"
    )
    st.plotly_chart(fig, use_container_width=True)


# ===========================
# Page 3: Operations
# ===========================
elif page == "🚚 Operations & Predictive Insights":
    st.markdown("# OPERATIONS & PREDICTIVE INSIGHTS")
    st.markdown("---")

    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    on_time = (f["DeliveryDays"] <= 3).sum() / len(f) * 100 if len(f) > 0 else 0
    avg_delivery = f["DeliveryDays"].mean()
    return_rate = (
        (f["ReturnStatus"] == "Returned").sum() / len(f) * 100 if len(f) > 0 else 0
    )
    avg_churn = f["ChurnRisk"].mean()

    col1.metric("🚚 On-Time Delivery %", f"{on_time:.2f}%", help="Target: 90%")
    col2.metric("📦 Avg Delivery Days", f"{avg_delivery:.2f}", help="Target: <3 days")
    col3.metric("🔄 Return Rate %", f"{return_rate:.2f}%")
    col4.metric("⚠️ Avg Churn Risk", f"{avg_churn:.2f}", help="Scale: 0-15")

    st.markdown("---")

    # Payment Methods & Churn Prediction
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Payment Method Distribution")
        payment = f["PaymentMethod"].value_counts().reset_index()
        payment.columns = ["Method", "Count"]
        payment["CountM"] = payment["Count"] / 1e6
        fig = px.pie(
            payment,
            names="Method",
            values="CountM",
            hole=0.5,
            color_discrete_sequence=px.colors.sequential.Plasma,
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Churn Prediction")
        avg_churn_val = f["ChurnRisk"].mean()
        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=avg_churn_val,
                domain={"x": [0, 1], "y": [0, 1]},
                gauge={
                    "axis": {"range": [0, 15]},
                    "bar": {"color": "darkred"},
                    "steps": [
                        {"range": [0, 5], "color": "lightgreen"},
                        {"range": [5, 10], "color": "lightyellow"},
                        {"range": [10, 15], "color": "lightcoral"},
                    ],
                    "threshold": {
                        "line": {"color": "red", "width": 4},
                        "thickness": 0.75,
                        "value": 12,
                    },
                },
                title={"text": "Churn Risk Score"},
            )
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Delivery Performance & Festival Orders
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Average Delivery Days by Tier")
        tier_delivery = f.groupby("CustomerTier")["DeliveryDays"].mean().reset_index()
        fig = px.bar(
            tier_delivery,
            x="CustomerTier",
            y="DeliveryDays",
            text=tier_delivery["DeliveryDays"].apply(lambda x: f"{x:.1f}"),
            labels={
                "DeliveryDays": "Avg Delivery Days",
                "CustomerTier": "Customer Tier",
            },
        )
        fig.update_traces(marker_color="rgb(158,154,200)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Festival Orders")
        festival = (
            f[f["IsFestivalSale"] == 1]["FestivalName"].value_counts().reset_index()
        )
        festival.columns = ["Festival", "Orders"]
        festival["OrdersK"] = festival["Orders"] / 1000
        fig = px.pie(
            festival.head(6),
            names="Festival",
            values="OrdersK",
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.Sunset,
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Supplier Performance
    st.markdown("### Supplier Performance Overview")
    supplier_perf = (
        f.groupby(["Supplier", "SupplierDelay"]).size().reset_index(name="Count")
    )
    supplier_perf_pivot = supplier_perf.pivot(
        index="Supplier", columns="SupplierDelay", values="Count"
    ).fillna(0)
    supplier_perf_pivot["Total"] = supplier_perf_pivot.sum(axis=1)
    supplier_perf_pivot = supplier_perf_pivot.sort_values(
        "Total", ascending=False
    ).head(10)
    st.dataframe(supplier_perf_pivot, use_container_width=True)

    # Seasonal Planning
    st.markdown("### Seasonal Planning - Revenue by Quarter")
    seasonal = (
        f.groupby(["OrderYear", "OrderQuarter"])["FinalAmount"].sum().reset_index()
    )
    seasonal["FinalAmountBn"] = seasonal["FinalAmount"] / 1e9
    seasonal["YearQuarter"] = (
        seasonal["OrderYear"].astype(str) + "-Q" + seasonal["OrderQuarter"].astype(str)
    )
    fig = px.area(
        seasonal,
        x="YearQuarter",
        y="FinalAmountBn",
        labels={"FinalAmountBn": "Revenue (Billion ₹)", "YearQuarter": "Year-Quarter"},
        color_discrete_sequence=["rgb(102,194,165)"],
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)


# ===========================
# Page 4: Customer Analytics
# ===========================
elif page == "👥 Customer Analytics":
    st.markdown("# CUSTOMER ANALYTICS")
    st.markdown("---")

    # Customer Segmentation
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Customer Tier Distribution")
        tier_dist = f["CustomerTier"].value_counts().reset_index()
        tier_dist.columns = ["Tier", "Count"]
        tier_dist["CountK"] = tier_dist["Count"] / 1000
        fig = px.bar(
            tier_dist,
            x="Tier",
            y="CountK",
            text=tier_dist["CountK"].apply(lambda x: f"{x:.0f}K"),
            labels={"CountK": "Customers (K)", "Tier": "Customer Tier"},
        )
        fig.update_traces(marker_color="rgb(102,194,165)", textposition="outside")
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Prime vs Non-Prime Revenue")
        prime_rev = f.groupby("IsPrimeMember")["FinalAmount"].sum().reset_index()
        prime_rev["IsPrimeMember"] = prime_rev["IsPrimeMember"].map(
            {1: "Prime", 0: "Non-Prime"}
        )
        prime_rev["FinalAmountBn"] = prime_rev["FinalAmount"] / 1e9
        fig = px.pie(
            prime_rev,
            names="IsPrimeMember",
            values="FinalAmountBn",
            hole=0.4,
            color_discrete_map={
                "Prime": "rgb(255,193,7)",
                "Non-Prime": "rgb(158,1,66)",
            },
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Geographic Analysis
    st.markdown("### Top Cities by Revenue")
    city_rev = (
        f.groupby("CustomerCity")["FinalAmount"]
        .sum()
        .reset_index()
        .sort_values("FinalAmount", ascending=False)
        .head(15)
    )
    city_rev["FinalAmountBn"] = city_rev["FinalAmount"] / 1e9
    fig = px.bar(
        city_rev,
        y="CustomerCity",
        x="FinalAmountBn",
        orientation="h",
        text=city_rev["FinalAmountBn"].apply(lambda x: f"₹{x:.2f}bn"),
        labels={"FinalAmountBn": "Revenue (Bn ₹)", "CustomerCity": "City"},
    )
    fig.update_traces(marker_color="rgb(252,141,98)", textposition="outside")
    fig.update_layout(
        showlegend=False, height=500, yaxis={"categoryorder": "total ascending"}
    )
    st.plotly_chart(fig, use_container_width=True)

    # Customer Ratings
    st.markdown("### Customer Rating Distribution")
    cust_rating = f["CustomerRating"].dropna().value_counts().sort_index().reset_index()
    cust_rating.columns = ["Rating", "Count"]
    cust_rating["CountK"] = cust_rating["Count"] / 1000
    fig = px.bar(
        cust_rating,
        x="Rating",
        y="CountK",
        text=cust_rating["CountK"].apply(lambda x: f"{x:.0f}K"),
        labels={"CountK": "Count (K)", "Rating": "Customer Rating"},
    )
    fig.update_traces(marker_color="rgb(141,160,203)", textposition="outside")
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)


# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info(
    "Amazon India Sales Analytics Dashboard (2015-2025)\n\n"
    "Comprehensive e-commerce analytics platform with advanced visualizations and insights."
)

st.subheader("Payment Method Share")
pm_share = f.groupby("PaymentMethod")["FinalAmount"].sum().sort_values(ascending=False)
st.write(pm_share)
