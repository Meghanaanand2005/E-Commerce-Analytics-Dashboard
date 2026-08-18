import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Customer Segmentation Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "outputs"

CUSTOMER_FILE = OUTPUT_DIR / "customer_segmentation_final.csv"
CLUSTER_FILE = OUTPUT_DIR / "cluster_summary.csv"
STRATEGY_FILE = OUTPUT_DIR / "customer_strategy.csv"
PCA_FILE = OUTPUT_DIR / "pca_results.csv"


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    customers = pd.read_csv(CUSTOMER_FILE)
    clusters = pd.read_csv(CLUSTER_FILE)
    strategy = pd.read_csv(STRATEGY_FILE)
    pca = pd.read_csv(PCA_FILE)

    return customers, clusters, strategy, pca


try:

    customer_df, cluster_df, strategy_df, pca_df = load_data()

except Exception as e:

    st.error("Unable to load dashboard data.")

    st.write("Please make sure these files exist inside the outputs folder:")

    st.code(
        """
outputs/
├── customer_segmentation_final.csv
├── cluster_summary.csv
├── customer_strategy.csv
└── pca_results.csv
"""
    )

    st.exception(e)

    st.stop()


# ============================================================
# TITLE
# ============================================================

st.title("📊 Customer Segmentation Analytics")

st.markdown(
    """
### AI-Powered Customer Intelligence Dashboard

This dashboard analyzes customer purchasing behavior using
**RFM analysis, K-Means clustering and PCA visualization**
to identify valuable customer groups and support targeted
marketing strategies.
"""
)

st.divider()


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.header("🔎 Dashboard Filters")

segments = sorted(
    customer_df["Customer_Segment"]
    .dropna()
    .unique()
)

selected_segments = st.sidebar.multiselect(
    "Customer Segment",
    segments,
    default=segments
)


# ============================================================
# FILTER DATA
# ============================================================

filtered_df = customer_df[
    customer_df["Customer_Segment"].isin(selected_segments)
].copy()


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_customers = filtered_df["User_ID"].nunique()

total_revenue = filtered_df["Monetary"].sum()

avg_customer_value = (
    filtered_df["Monetary"].mean()
    if len(filtered_df) > 0
    else 0
)

avg_recency = (
    filtered_df["Recency"].mean()
    if len(filtered_df) > 0
    else 0
)


# ============================================================
# KPI CARDS
# ============================================================

st.subheader("📌 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "👥 Customers",
    f"{total_customers:,}"
)

col2.metric(
    "💰 Total Revenue",
    f"₹{total_revenue:,.2f}"
)

col3.metric(
    "💳 Avg Customer Value",
    f"₹{avg_customer_value:,.2f}"
)

col4.metric(
    "📅 Avg Recency",
    f"{avg_recency:.0f} days"
)


st.divider()


# ============================================================
# SEGMENT DISTRIBUTION
# ============================================================

st.subheader("🎯 Customer Segment Overview")

segment_chart = (
    filtered_df["Customer_Segment"]
    .value_counts()
    .reset_index()
)

segment_chart.columns = [
    "Customer_Segment",
    "Customers"
]

fig_segment = px.bar(
    segment_chart,
    x="Customer_Segment",
    y="Customers",
    title="Customers by Segment",
    text="Customers"
)

fig_segment.update_traces(
    textposition="outside"
)

fig_segment.update_layout(
    xaxis_title="Customer Segment",
    yaxis_title="Number of Customers"
)

st.plotly_chart(
    fig_segment,
    use_container_width=True
)


# ============================================================
# REVENUE BY SEGMENT
# ============================================================

segment_revenue = (
    filtered_df
    .groupby("Customer_Segment")
    .agg(
        Revenue=("Monetary", "sum"),
        Customers=("User_ID", "nunique")
    )
    .reset_index()
)

fig_revenue = px.bar(
    segment_revenue,
    x="Customer_Segment",
    y="Revenue",
    title="Revenue Contribution by Customer Segment",
    text_auto=".2s"
)

fig_revenue.update_layout(
    xaxis_title="Customer Segment",
    yaxis_title="Revenue (₹)"
)

st.plotly_chart(
    fig_revenue,
    use_container_width=True
)


# ============================================================
# RECENCY VS MONETARY
# ============================================================

st.subheader("📈 Customer Value Analysis")

fig_scatter = px.scatter(
    filtered_df,
    x="Recency",
    y="Monetary",
    color="Customer_Segment",
    hover_data=[
        "User_ID",
        "Frequency",
        "Average_Transaction"
    ],
    title="Recency vs Monetary Customer Segmentation",
    labels={
        "Recency": "Recency (Days)",
        "Monetary": "Customer Revenue (₹)"
    }
)

fig_scatter.update_layout(
    legend_title="Customer Segment"
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)


# ============================================================
# RFM ANALYSIS
# ============================================================

st.subheader("📊 RFM Customer Analysis")

rfm_col1, rfm_col2, rfm_col3 = st.columns(3)

rfm_col1.metric(
    "Average Recency",
    f"{filtered_df['Recency'].mean():.1f} days"
)

rfm_col2.metric(
    "Average Frequency",
    f"{filtered_df['Frequency'].mean():.1f}"
)

rfm_col3.metric(
    "Average Monetary",
    f"₹{filtered_df['Monetary'].mean():,.2f}"
)


# RFM score distribution
if "RFM_Score" in filtered_df.columns:

    rfm_distribution = (
        filtered_df["RFM_Score"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    rfm_distribution.columns = [
        "RFM_Score",
        "Customers"
    ]

    fig_rfm = px.bar(
        rfm_distribution,
        x="RFM_Score",
        y="Customers",
        title="RFM Score Distribution",
        text="Customers"
    )

    st.plotly_chart(
        fig_rfm,
        use_container_width=True
    )


# ============================================================
# CLUSTER PROFILE
# ============================================================

st.subheader("🤖 K-Means Cluster Analysis")

display_cluster = cluster_df.copy()

st.dataframe(
    display_cluster,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# PCA VISUALIZATION
# ============================================================

st.subheader("🧠 PCA Cluster Visualization")

if "PC1" in pca_df.columns and "PC2" in pca_df.columns:

    # Merge segment information if required
    if "Customer_Segment" not in pca_df.columns:

        pca_display = pca_df.merge(
            customer_df[
                ["ML_Cluster", "Customer_Segment"]
            ],
            on="ML_Cluster",
            how="left"
        )

    else:

        pca_display = pca_df.copy()

    fig_pca = px.scatter(
        pca_display,
        x="PC1",
        y="PC2",
        color="Customer_Segment",
        hover_data=["ML_Cluster"],
        title="PCA Visualization of Customer Clusters"
    )

    st.plotly_chart(
        fig_pca,
        use_container_width=True
    )

    st.caption(
        "PCA explains 100% of the variance because the clustering "
        "model uses two standardized features: Recency and Monetary."
    )


# ============================================================
# BUSINESS STRATEGY
# ============================================================

st.subheader("💡 Business Recommendations")

strategy_display = strategy_df.copy()

if selected_segments:

    strategy_display = strategy_display[
        strategy_display["Customer_Segment"].isin(
            selected_segments
        )
    ]

st.dataframe(
    strategy_display,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# KEY BUSINESS INSIGHTS
# ============================================================

st.divider()

st.subheader("🚀 Key Business Insights")

st.markdown(
    """
### 🟢 High-Value Active
These customers represent the strongest current customer group.
Focus on **retention, loyalty programs, personalized recommendations
and premium offers**.

### 🔴 High-Value At Risk
This segment contributes substantial revenue but has relatively
high recency. These customers should receive **win-back campaigns,
personalized discounts and re-engagement communication**.

### 🔵 Active Low-Value
These customers are recently active but generate lower monetary value.
Use **cross-selling, bundles and product recommendations** to increase
their customer lifetime value.

### ⚪ Low-Value Dormant
These customers show both low monetary value and high recency.
Use **low-cost reactivation campaigns** and targeted incentives.
"""
)


# ============================================================
# PROJECT METHODOLOGY
# ============================================================

with st.expander("🔬 View Project Methodology"):

    st.markdown(
        """
        **1. Data Cleaning**

        Transaction data was cleaned and transformed for analysis.

        **2. Customer-Level Analysis**

        Transaction-level information was aggregated to customer level.

        **3. RFM Analysis**

        Recency, Frequency and Monetary metrics were calculated.

        **4. Machine Learning**

        K-Means clustering was applied using standardized
        Recency and Monetary features.

        **5. Cluster Selection**

        Multiple K values were evaluated using silhouette scores.

        **6. Final Model**

        Four clusters were selected with a silhouette score of **0.4075**.

        **7. PCA**

        PCA was used to visualize the resulting customer clusters.

        **8. Business Strategy**

        Each customer segment was mapped to a targeted marketing strategy.
        """
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Customer Segmentation Analysis | RFM + K-Means + PCA | "
    "Data Analytics Capstone Project"
)