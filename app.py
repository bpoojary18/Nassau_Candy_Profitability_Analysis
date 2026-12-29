import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import textwrap


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nassau Candy | Profitability Intelligence",
    page_icon="🍫",
    layout="wide"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""

<style>
.stApp {
    background-color: #101827;
    color: #F5F5F5;
}

[data-testid="stSidebar"] {
    background-color: #182437;
}

[data-testid="stMetric"] {
    background-color: #1E2A3B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #34445C;
}

[data-testid="stMetric"]:hover {
    background-color: #26364B !important;
    outline: 1px solid #D6B56D !important;
    box-shadow: 0 6px 20px rgba(214, 181, 109, 0.25) !important;
    transform: translateY(-3px);
}


[data-testid="stMetricLabel"] {
    color: #C1CAD8;
}

[data-testid="stMetricValue"] {
    color: #E7C77E;
}

h1, h2, h3 {
    color: #E7C77E !important;
}

.stCaption {
    color: #AAB6C8;
}



.st-key-product_highlights [data-testid="column"]:nth-child(2) [data-testid="stMetricValue"] {
    font-size: 0.65rem !important;
    white-space: normal !important;
    overflow-wrap: anywhere;
    line-height: 1.5;
}
.best-product-card h3 {
    font-size: 16px !important;
    font-weight: 400 !important;
    color: #E7C77E !important;
    line-height: 1.5 !important;
    overflow-wrap: anywhere;
}

.best-product-card p {
    font-size: 14px;
    color: #C1CAD8;
}
/* Compact Sidebar Spacing */

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.5rem;
}

[data-testid="stSidebar"] .stSelectbox,
[data-testid="stSidebar"] .stDateInput {
    margin-bottom: -8px;
}

[data-testid="stSidebar"] hr {
    margin-top: 8px;
    margin-bottom: 8px;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    margin-bottom: 5px;
}
</style>


""", unsafe_allow_html=True)

# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    base = Path("outputs")

    df = pd.read_csv(base / "Nassau_Candy_Cleaned.csv")
    product = pd.read_csv(base / "Product_Level_Profitability.csv")
    division = pd.read_csv(base / "Division_Performance.csv")
    cost = pd.read_csv(base / "Cost_Margin_Diagnostics.csv")
    revenue = pd.read_csv(base / "Revenue_Concentration.csv")
    profit = pd.read_csv(base / "Profit_Concentration.csv")

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    return df, product, division, cost, revenue, profit


df, product, division, cost, revenue, profit = load_data()

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown(
    """
    <div style="padding: 8px 0 4px 0;">
        <p style="
            font-size: 19px;
            font-weight: 700;
            color: #E7C77E;
            margin: 0;
            letter-spacing: 1px;
        ">🍫 NASSAU CANDY</p>
        <p style="
            font-size: 10px;
            color: #AAB7C8;
            letter-spacing: 2px;
            margin: 5px 0 0 2px;
        ">PROFITABILITY INTELLIGENCE</p>
    </div>
    """,
    unsafe_allow_html=True
)
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Product Profitability",
        "Division Performance",
        "Cost & Margin Diagnostics",
        "Profit Concentration",
        "Business Insights"
    ],
    key="selected_page"
)

st.sidebar.divider()
st.sidebar.caption("Data Source: Nassau Candy Distributor")
st.sidebar.caption("Business Intelligence Dashboard")
# ==========================================
# PAGE NAVIGATION SETTINGS
# ==========================================

pages = [
    "Executive Overview",
    "Product Profitability",
    "Division Performance",
    "Cost & Margin Diagnostics",
    "Profit Concentration",
    "Business Insights"
]

current_index = pages.index(page)

# ==========================================
# FILTERS
# ==========================================

st.sidebar.subheader("Analysis Filters")

divisions = ["All"] + sorted(df["Division"].dropna().unique().tolist())

selected_division = st.sidebar.selectbox(
    "Division",
    divisions
)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Order Date"].dt.date >= start_date) &
    (df["Order Date"].dt.date <= end_date)
].copy()

if selected_division != "All":
    filtered_df = filtered_df[
        filtered_df["Division"] == selected_division
    ]

# ==========================================
# FILTERED KPI CALCULATIONS
# ==========================================

total_revenue = filtered_df["Sales"].sum()
total_profit = filtered_df["Gross Profit"].sum()
total_cost = filtered_df["Cost"].sum()
total_units = filtered_df["Units"].sum()

gross_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)


# ==========================================
# DASHBOARD HEADER
# ==========================================


st.markdown(
    """
<div style="padding:12px 5px 25px 5px; border-bottom:1px solid #34445C;">
<p style="color:#D6B56D; font-size:13px; font-weight:600; letter-spacing:2px; margin-bottom:12px;">
BUSINESS INTELLIGENCE / PROFITABILITY ANALYSIS
</p>
<h1 style="color:#E7C77E; font-size:42px; font-weight:700; margin-bottom:10px;">
Profitability Intelligence
</h1>
<p style="color:#C1CAD8; font-size:16px; margin-bottom:12px;">
Turning product performance data into meaningful business insights and profitability decisions.
</p>
<p style="color:#8F9FB5; font-size:13px; margin-bottom:0;">
NASSAU CANDY DISTRIBUTOR | PRODUCT & MARGIN ANALYTICS
</p>
</div>
""",
    unsafe_allow_html=True
)
st.divider()
product_summary = pd.read_csv(
    "outputs/Product_Level_Profitability.csv"
)

total_revenue = product_summary["Total_Sales"].sum()
total_profit = product_summary["Total_Profit"].sum()
total_cost = product_summary["Total_Cost"].sum()

gross_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0 else 0
)
# ==========================================
# EXECUTIVE OVERVIEW
# ==========================================

if page == "Executive Overview":

    st.subheader("Executive Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Revenue", f"${total_revenue:,.2f}")
    c2.metric("Gross Profit", f"${total_profit:,.2f}")
    c3.metric("Total Cost", f"${total_cost:,.2f}")
    c4.metric("Gross Margin", f"{gross_margin:.2f}%")

    
    st.divider()

    # ==========================================
    # EXECUTIVE SUMMARY
    # ==========================================

    st.subheader("🏆 Product Highlights")

    st.write(
        "A detailed overview of product profitability "
        "and overall business performance."
    )

    summary_revenue = product_summary["Total_Sales"].sum()
    summary_profit = product_summary["Total_Profit"].sum()
    summary_cost = product_summary["Total_Cost"].sum()

    summary_margin = (
        summary_profit / summary_revenue * 100
        if summary_revenue != 0 else 0
    )

    summary_products = product_summary["Product ID"].nunique()

    best_product = product_summary.loc[
        product_summary["Total_Profit"].idxmax()
    ]

   
   
    with st.container(key="product_highlights"):
        col1, col2 = st.columns(2)

        col1.metric(
            "Total Products",
            summary_products
        )
        
        product_name = best_product["Product Name"]

        col2.markdown(
            f'<div style="background-color:#1E2A3B; padding:24px; min-height:115px; border-radius:14px; border:1px solid #34445C; box-shadow:0 4px 12px rgba(0,0,0,0.15); box-sizing:border-box;">'
            f'<p style="color:#C1CAD8; font-size:14px; margin-bottom:16px;">Best Performing Product</p>'
            f'<p style="color:#E7C77E; font-size:30px; font-weight:400; line-height:1.5; margin:0; overflow-wrap:anywhere;">{product_name}</p>'
            f'</div>',
            unsafe_allow_html=True
        )






    st.divider()

    st.subheader("Revenue and Profit Trend")

    monthly = (
        filtered_df.groupby(
            filtered_df["Order Date"].dt.to_period("M")
        )[["Sales", "Gross Profit"]].sum().reset_index()
    )

    monthly["Order Date"] = monthly["Order Date"].astype(str)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
            x=monthly["Order Date"],
            y=monthly["Sales"],
            name="Revenue",
            mode="lines+markers",
            line=dict(color="#E7C77E", width=3),
            marker=dict(size=7)
        ))

    fig.add_trace(go.Scatter(
            x=monthly["Order Date"],
            y=monthly["Gross Profit"],
            name="Gross Profit",
            mode="lines+markers",
            line=dict(color="#78A9D1", width=3),
            marker=dict(size=7)
        ))                    

    
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101827",
        plot_bgcolor="#1E2A3B",
        height=450,

        title=dict(
            text="Monthly Revenue vs Gross Profit",
            font=dict(size=20, color="#E7C77E")
        ),

        xaxis=dict(
            title="Month",
            showgrid=False,
            showline=True,
            linecolor="#34445C"
        ),

        yaxis=dict(
            title="Amount ($)",
            gridcolor="#34445C",
            zeroline=False
        ),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),

        hovermode="x unified",
        margin=dict(l=50, r=30, t=90, b=50)
    )


    st.plotly_chart(fig, use_container_width=True)
    st.divider()

    st.subheader("💡 Revenue vs Profit Performance")

    profit_per_100 = gross_margin

    st.markdown(
        f"""
        <div style="
            background-color:#1E2A3B;
            padding:22px;
            border-radius:14px;
            border:1px solid #34445C;
        ">
            <p style="color:#C1CAD8; font-size:14px;">
                Profit Generated for Every $100 of Revenue
            </p>
            <h2 style="color:#E7C77E; margin:0;">
                ${profit_per_100:.2f}
            </h2>
            <p style="color:#C1CAD8; font-size:13px; margin-top:10px;">
                This represents the gross profit retained from every
                $100 in sales before other operating expenses.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    left, right = st.columns(2)

    division_view = division.copy()

    if selected_division != "All":
        division_view = division_view[
            division_view["Division"] == selected_division
        ]

    with left:
        st.subheader("Revenue by Division")

        fig = px.pie(
            division_view,
            names="Division",
            values="Total_Revenue",
            hole=0.55,
            color_discrete_sequence=["#E7C77E", "#78A9D1", "#8FAF9D"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101827",
            height=380
        )

        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.subheader("Profit by Division")

        fig = px.bar(
            division_view,
            x="Division",
            y="Total_Profit",
            color="Division",
            color_discrete_sequence=["#78A9D1", "#8FAF9D", "#A99BCB"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101827",
            height=380,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

# ==========================================
# PRODUCT PROFITABILITY
# ==========================================

elif page == "Product Profitability":

    st.subheader("Product Performance Intelligence")

    product_view = product.copy()

    if selected_division != "All":
        product_view = product_view[
            product_view["Division"] == selected_division
        ]

    search = st.text_input("Search for a product")

    if search:
        product_view = product_view[
            product_view["Product Name"].str.contains(
                search, case=False, na=False
            )
        ]

    if product_view.empty:

        st.warning("No products found. Try changing your search or division filter.")

    else:

        # ==========================================
        # ORGANIZED PRODUCT ANALYSIS TABS
        # ==========================================

        tab1, tab2, tab3 = st.tabs([
            "📊 Product Overview",
            "🏆 Profitability Classification",
            "📈 Top vs Bottom Products"
        ])

        # ==========================================
        # TAB 1: PRODUCT OVERVIEW
        # ==========================================

        with tab1:

            left, right = st.columns(2)

            with left:

                st.subheader("Top 5 Products by Profit")

                top = product_view.nlargest(
                    5, "Total_Profit"
                )

                fig = px.bar(
                    top,
                    x="Total_Profit",
                    y="Product Name",
                    orientation="h",
                    color="Gross_Margin_Percent",
                    color_continuous_scale="Blues"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#101827",
                    height=380
                )

                st.plotly_chart(
                    fig, use_container_width=True
                )

            with right:

                st.subheader("Revenue vs Profit")

                fig = px.scatter(
                    product_view,
                    x="Total_Sales",
                    y="Total_Profit",
                    size="Total_Units",
                    color="Division",
                    hover_name="Product Name",
                    hover_data=["Gross_Margin_Percent"]
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#101827",
                    height=380
                )

                st.plotly_chart(
                    fig, use_container_width=True
                )

            with st.expander("View Complete Product Performance Table"):

                st.dataframe(
                    product_view.sort_values(
                        "Total_Profit", ascending=False
                    ),
                    use_container_width=True,
                    hide_index=True
                )

        # ==========================================
        # TAB 2: PROFITABILITY CLASSIFICATION
        # ==========================================

        with tab2:

            st.write(
                "Products are classified according to their "
                "contribution to overall profitability."
            )

            high_threshold = product_view[
                "Total_Profit"
            ].quantile(0.75)

            low_threshold = product_view[
                "Total_Profit"
            ].quantile(0.25)

            product_view["Profitability_Status"] = (
                product_view["Total_Profit"].apply(
                    lambda x: "High Performing"
                    if x >= high_threshold
                    else "Low Performing"
                    if x <= low_threshold
                    else "Medium Performing"
                )
            )

            classification_summary = (
                product_view["Profitability_Status"]
                .value_counts()
                .reset_index()
            )

            classification_summary.columns = [
                "Performance Category",
                "Product Count"
            ]

            left, right = st.columns(2)

            with left:

                st.subheader("Classification Summary")

                st.dataframe(
                    classification_summary,
                    use_container_width=True,
                    hide_index=True
                )

            with right:

                st.subheader("Performance Distribution")

                fig_classification = px.pie(
                    classification_summary,
                    names="Performance Category",
                    values="Product Count",
                    hole=0.5,
                    color_discrete_sequence=[
                        "#78A9D1",
                        "#8FAF9D",
                        "#A99BCB"
                    ]
                )

                fig_classification.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#101827",
                    height=350
                )

                st.plotly_chart(
                    fig_classification,
                    use_container_width=True
                )

            with st.expander("View Detailed Product Classification"):

                st.dataframe(
                    product_view[
                        [
                            "Product Name",
                            "Total_Profit",
                            "Profitability_Status"
                        ]
                    ].sort_values(
                        "Total_Profit",
                        ascending=False
                    ),
                    use_container_width=True,
                    hide_index=True
                )

        # ==========================================
        # TAB 3: TOP VS BOTTOM PRODUCTS
        # ==========================================

        with tab3:

            st.write(
                "Compare the highest and lowest "
                "profit-generating products."
            )

            top_10 = product_view.nlargest(
                10, "Total_Profit"
            )

            bottom_10 = product_view.nsmallest(
                10, "Total_Profit"
            )

            comparison_df = pd.concat([
                top_10.assign(Category="Top 10"),
                bottom_10.assign(Category="Bottom 10")
            ])

            st.subheader("Top 10 vs Bottom 10 Comparison")

            st.dataframe(
                comparison_df[
                    [
                        "Product Name",
                        "Total_Profit",
                        "Category"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            fig_comparison = px.bar(
                comparison_df,
                x="Product Name",
                y="Total_Profit",
                color="Category",
                barmode="group",
                color_discrete_map={
                    "Top 10": "#78A9D1",
                    "Bottom 10": "#A99BCB"
                }
            )

            fig_comparison.update_layout(
                template="plotly_dark",
                paper_bgcolor="#101827",
                height=450,
                xaxis_title="Product Name",
                yaxis_title="Total Profit",
                xaxis_tickangle=-45
            )

            st.plotly_chart(
                fig_comparison,
                use_container_width=True
            )

# ==========================================
    # GROSS PROFIT MARGIN ANALYSIS
    # ==========================================

    st.divider()

    st.header("📊 Gross Profit Margin Analysis")

    st.write(
        "This analysis identifies products with strong "
        "and weak gross profit margins."
    )

    margin_df = product_view.copy()

    top_margin = margin_df.nlargest(
        10, "Gross_Margin_Percent"
    )

    bottom_margin = margin_df.nsmallest(
        10, "Gross_Margin_Percent"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🏆 Top 10 Gross Margin Products")
        st.dataframe(
            top_margin[
                ["Product Name", "Gross_Margin_Percent"]
            ],
            use_container_width=True
        )

    with col2:
        st.subheader("⚠️ Bottom 10 Gross Margin Products")
        st.dataframe(
            bottom_margin[
                ["Product Name", "Gross_Margin_Percent"]
            ],
            use_container_width=True
        )

    margin_comparison = pd.concat([
        top_margin.assign(Category="Top 10"),
        bottom_margin.assign(Category="Bottom 10")
    ])

    fig_margin = px.bar(
        margin_comparison,
        x="Product Name",
        y="Gross_Margin_Percent",
        color="Category",
        title="Top 10 vs Bottom 10 Gross Profit Margins",
        barmode="group"
    )

    fig_margin.update_layout(
        xaxis_title="Product Name",
        yaxis_title="Gross Margin (%)",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_margin,
        use_container_width=True
    )
# ==========================================
    # REVENUE VS PROFIT CONTRIBUTION
    # ==========================================

    st.divider()

    st.header("⚖️ Revenue vs Profit Contribution Analysis")

    st.write(
        "This analysis compares each product's share of total revenue "
        "with its share of total profit."
    )

    contribution_df = product_view.copy()

    fig_contribution = px.scatter(
        contribution_df,
        x="Revenue_Contribution_Percent",
        y="Profit_Contribution_Percent",
        color="Performance_Category",
        hover_name="Product Name",
        title="Revenue Contribution vs Profit Contribution",
        size="Total_Sales",
        size_max=35
    )

    fig_contribution.add_shape(
        type="line",
        x0=0,
        y0=0,
        x1=100,
        y1=100,
        line=dict(dash="dash")
    )

    fig_contribution.update_layout(
        xaxis_title="Revenue Contribution (%)",
        yaxis_title="Profit Contribution (%)"
    )

    st.plotly_chart(
        fig_contribution,
        use_container_width=True
    )

    st.subheader("Product Contribution Details")

    st.dataframe(
        contribution_df[
            [
                "Product Name",
                "Revenue_Contribution_Percent",
                "Profit_Contribution_Percent",
                "Total_Profit",
                "Performance_Category"
            ]
        ].sort_values(
            by="Profit_Contribution_Percent",
            ascending=False
        ),
        use_container_width=True
    ) 
# ==========================================
    # OVERALL PRODUCT PERFORMANCE RANKING
    # ==========================================

    st.divider()

    st.header("🏅 Overall Product Performance Ranking")

    st.write(
        "Products are ranked using multiple profitability "
        "and revenue performance indicators."
    )

    ranking_df = product_view.copy()

    # Normalize performance metrics
    ranking_df["Revenue_Score"] = (
        ranking_df["Total_Sales"] /
        ranking_df["Total_Sales"].max()
    )

    ranking_df["Profit_Score"] = (
        ranking_df["Total_Profit"] /
        ranking_df["Total_Profit"].max()
    )

    ranking_df["Margin_Score"] = (
        ranking_df["Gross_Margin_Percent"] /
        ranking_df["Gross_Margin_Percent"].max()
    )

    # Calculate overall performance score
    ranking_df["Overall_Performance_Score"] = (
        ranking_df["Revenue_Score"] * 0.25 +
        ranking_df["Profit_Score"] * 0.35 +
        ranking_df["Margin_Score"] * 0.40
    ) * 100

    # Rank products
    ranking_df["Overall_Rank"] = (
        ranking_df["Overall_Performance_Score"]
        .rank(ascending=False, method="dense")
        .astype(int)
    )

    ranking_df = ranking_df.sort_values(
        by="Overall_Rank"
    )

    st.subheader("Top Performing Products")

    st.dataframe(
        ranking_df[
            [
                "Overall_Rank",
                "Product Name",
                "Total_Sales",
                "Total_Profit",
                "Gross_Margin_Percent",
                "Overall_Performance_Score"
            ]
        ].head(15),
        use_container_width=True
    )

    # Top 10 ranking chart
    fig_ranking = px.bar(
        ranking_df.head(10),
        x="Product Name",
        y="Overall_Performance_Score",
        title="Top 10 Products – Overall Performance Score",
        color="Overall_Performance_Score",
        text_auto=".2f"
    )

    fig_ranking.update_layout(
        xaxis_title="Product Name",
        yaxis_title="Performance Score",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_ranking,
        use_container_width=True
    )       
# ==========================================
# DIVISION PERFORMANCE
# ==========================================

elif page == "Division Performance":

    st.subheader("Division Performance Analysis")

    division_view = division.copy()

    if selected_division != "All":
        division_view = division_view[
            division_view["Division"] == selected_division
        ]

    st.dataframe(
        division_view,
        use_container_width=True,
        hide_index=True
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Revenue Contribution")

        fig = px.pie(
            division_view,
            names="Division",
            values="Revenue_Contribution_Percent",
            hole=0.5
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101827"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Gross Margin Comparison")

        fig = px.bar(
            division_view,
            x="Division",
            y="Gross_Margin_Percent",
            color="Gross_Margin_Percent"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101827"
        )

        st.plotly_chart(fig, use_container_width=True)
# ==========================================
    # DIVISION-WISE PRODUCT PERFORMANCE
    # ==========================================

    st.divider()

    st.header("🏢 Division-Wise Product Performance")

    st.write(
        "This analysis compares revenue, profit and margins "
        "across different product divisions."
    )

    division_df = product_summary.copy()

    if selected_division != "All":
        division_df = division_df[
            division_df["Division"] == selected_division
        ]

    division_summary = division_df.groupby("Division").agg(
        Total_Revenue=("Total_Sales", "sum"),
        Total_Profit=("Total_Profit", "sum"),
        Total_Cost=("Total_Cost", "sum"),
        Average_Margin=("Gross_Margin_Percent", "mean"),
        Product_Count=("Product Name", "nunique")
    ).reset_index()

    st.subheader("Division Performance Summary")

    st.dataframe(
        division_summary,
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        fig_div_revenue = px.bar(
            division_summary,
            x="Division",
            y="Total_Revenue",
            color="Division",
            title="Revenue by Division"
        )

        st.plotly_chart(
            fig_div_revenue,
            use_container_width=True,
            key="division_revenue_chart"
        )

    with col2:
        fig_div_profit = px.bar(
            division_summary,
            x="Division",
            y="Total_Profit",
            color="Division",
            title="Profit by Division"
        )

        st.plotly_chart(
            fig_div_profit,
            use_container_width=True,
            key="division_profit_chart"
        )

    fig_div_margin = px.bar(
        division_summary,
        x="Division",
        y="Average_Margin",
        color="Division",
        title="Average Gross Margin by Division"
    )

    st.plotly_chart(
        fig_div_margin,
        use_container_width=True,
        key="division_margin_chart"
    )
# ==========================================
# COST AND MARGIN DIAGNOSTICS
# ==========================================

elif page == "Cost & Margin Diagnostics":

    st.subheader("Cost and Margin Risk Analysis")

    cost_view = cost.copy()

    if selected_division != "All":
        cost_view = cost_view[
            cost_view["Division"] == selected_division
        ]

    threshold = st.slider(
        "Set Minimum Gross Margin Threshold (%)",
        min_value=0,
        max_value=100,
        value=50
    )

    cost_view["Margin_Status"] = cost_view[
        "Gross_Margin_Percent"
    ].apply(
        lambda x: "Low Margin" if x < threshold
        else "Acceptable Margin"
    )

    low = cost_view[
        cost_view["Margin_Status"] == "Low Margin"
    ]

    c1, c2 = st.columns(2)

    c1.metric("Products Below Threshold", len(low))
    c2.metric("Total Products", len(cost_view))

    st.subheader("Cost vs Revenue")

    fig = px.scatter(
        cost_view,
        x="Total_Revenue",
        y="Total_Cost",
        color="Margin_Status",
        size="Total_Profit",
        hover_name="Product Name"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101827",
        height=430
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Product Margin Details")

    st.dataframe(
        cost_view.sort_values("Gross_Margin_Percent"),
        use_container_width=True,
        hide_index=True
    )
# ==========================================
    # PRODUCT-LEVEL COST ANALYSIS
    # ==========================================

    st.divider()

    st.header("💵 Product-Level Cost Analysis")

    st.write(
        "This analysis examines product costs and their relationship "
        "with overall profitability."
    )

    cost_df = cost_view.copy()

    top_cost = cost_df.nlargest(10, "Total_Cost")
    bottom_cost = cost_df.nsmallest(10, "Total_Cost")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 10 Products by Cost")
        st.dataframe(
            top_cost[["Product Name", "Total_Cost"]],
            use_container_width=True
        )

    with col2:
        st.subheader("Bottom 10 Products by Cost")
        st.dataframe(
            bottom_cost[["Product Name", "Total_Cost"]],
            use_container_width=True
        )

    fig_cost_profit = px.scatter(
        cost_df,
        x="Total_Cost",
        y="Total_Profit",
        color="Margin_Status",
        hover_name="Product Name",
        size="Total_Units",
        title="Product Cost vs Profit Relationship",
        size_max=35
    )

    fig_cost_profit.update_layout(
        xaxis_title="Total Cost",
        yaxis_title="Total Profit"
    )

    st.plotly_chart(
        fig_cost_profit,
        use_container_width=True
    )

    st.subheader("Detailed Product Cost Table")

    st.dataframe(
        cost_df[
            [
                "Product Name",
                "Total_Cost",
                "Total_Profit",
                "Gross_Margin_Percent"
            ]
        ].sort_values(
            by="Total_Cost",
            ascending=False
        ),
        use_container_width=True
    )

# ==========================================
# PROFIT CONCENTRATION
# ==========================================

elif page == "Profit Concentration":

    st.subheader("Pareto 80/20 Analysis")

    revenue_view = revenue.copy()
    profit_view = profit.copy()

    if selected_division != "All":
        revenue_view = revenue_view[
            revenue_view["Division"] == selected_division
        ]

        profit_view = profit_view[
            profit_view["Division"] == selected_division
        ]

    tab1, tab2 = st.tabs([
        "📊 Pareto Analysis",
        "📋 Concentration Details"
    ])

    # ==========================================
    # TAB 1: PARETO ANALYSIS
    # ==========================================

    with tab1:

        left, right = st.columns(2)

        with left:

            st.subheader("Revenue Concentration")

            fig = px.bar(
                revenue_view,
                x="Product Name",
                y="Cumulative_Revenue_Percent",
                color_discrete_sequence=["#78A9D1"]
            )

            fig.add_hline(
                y=80,
                line_dash="dash",
                line_color="#E7C77E"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#101827",
                height=400,
                xaxis_tickangle=-45,
                yaxis_title="Cumulative Revenue (%)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            st.subheader("Profit Concentration")

            fig = px.bar(
                profit_view,
                x="Product Name",
                y="Cumulative_Profit_Percent",
                color_discrete_sequence=["#8FAF9D"]
            )

            fig.add_hline(
                y=80,
                line_dash="dash",
                line_color="#E7C77E"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#101827",
                height=400,
                xaxis_tickangle=-45,
                yaxis_title="Cumulative Profit (%)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        # ==========================================
        # DETAILED PROFIT PARETO ANALYSIS
        # ==========================================

        st.subheader("📊 Detailed Profit Pareto Analysis")

        pareto_df = profit_view.sort_values(
            by="Total_Profit",
            ascending=False
        ).copy()

        pareto_df["Cumulative_Profit"] = (
            pareto_df["Total_Profit"].cumsum()
        )

        total_profit_value = pareto_df["Total_Profit"].sum()

        if total_profit_value > 0:

            pareto_df["Cumulative_Profit_Percent"] = (
                pareto_df["Cumulative_Profit"] /
                total_profit_value
            ) * 100

            pareto_df["Product_Rank"] = range(
                1, len(pareto_df) + 1
            )

            fig_pareto = px.line(
                pareto_df,
                x="Product_Rank",
                y="Cumulative_Profit_Percent",
                markers=True,
                title="Cumulative Profit Contribution by Product"
            )

            fig_pareto.add_hline(
                y=80,
                line_dash="dash",
                line_color="#E7C77E",
                annotation_text="80% Profit Contribution"
            )

            fig_pareto.update_layout(
                template="plotly_dark",
                paper_bgcolor="#101827",
                height=400,
                xaxis_title="Product Rank",
                yaxis_title="Cumulative Profit (%)"
            )

            st.plotly_chart(
                fig_pareto,
                use_container_width=True,
                key="profit_concentration_pareto_chart"
            )

        else:
            st.info("No profit data available for Pareto analysis.")

    # ==========================================
    # TAB 2: CONCENTRATION DETAILS
    # ==========================================

    with tab2:

        st.subheader("80% Profit Contribution Summary")

        products_for_80 = profit_view[
            profit_view["Cumulative_Profit_Percent"] <= 80
        ]

        if len(products_for_80) < len(profit_view):
            products_for_80 = pd.concat([
                products_for_80,
                profit_view.iloc[[len(products_for_80)]]
            ])

        product_count_80 = len(products_for_80)
        total_products = len(profit_view)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Products",
            total_products
        )

        col2.metric(
            "Products Generating 80% Profit",
            product_count_80
        )

        col3.metric(
            "Product Share",
            f"{(product_count_80 / total_products) * 100:.2f}%"
            if total_products > 0 else "0%"
        )

        st.write(
            f"Approximately {product_count_80} products "
            "contribute to the first 80% of cumulative profit."
        )

        st.divider()

        with st.expander("📋 View Revenue Concentration Table"):

            st.dataframe(
                revenue_view,
                use_container_width=True,
                hide_index=True
            )

        with st.expander("📋 View Profit Concentration Table"):

            st.dataframe(
                profit_view,
                use_container_width=True,
                hide_index=True
            )

# ==========================================
# BUSINESS INSIGHTS
# ==========================================

elif page == "Business Insights":

    st.subheader("Business Intelligence & Strategic Insights")

    tab1, tab2, tab3 = st.tabs([
        "💡 Key Business Findings",
        "⚖️ Contribution Analysis",
        "🏅 Product Performance Ranking"
    ])

    # ==========================================
    # TAB 1: KEY BUSINESS FINDINGS
    # ==========================================

    with tab1:

        st.subheader("Key Business Findings")

        st.markdown("""
        ### 01 — Division Dominance

        Chocolate contributes 92.88% of total revenue
        and 95.06% of total gross profit.

        ### 02 — Margin Risk

        The Other division has the lowest gross margin
        at 44.84%.

        ### 03 — Product Concentration

        Five products account for at least 80% of
        total revenue and five products account for
        at least 80% of total profit.

        ### 04 — Business Recommendation

        Monitor low-margin products, review their cost
        structures and maintain the profitability of
        high-contributing products.
        """)

        st.info(
            "These findings are based on the complete "
            "cleaned dataset and the completed analysis."
        )

    # ==========================================
    # TAB 2: REVENUE VS PROFIT CONTRIBUTION
    # ==========================================

    with tab2:

        st.subheader("Revenue vs Profit Contribution Analysis")

        st.write(
            "This analysis compares each product's share of total revenue "
            "with its share of total profit."
        )

        contribution_df = product_summary.copy()

        fig_contribution = px.scatter(
            contribution_df,
            x="Revenue_Contribution_Percent",
            y="Profit_Contribution_Percent",
            color="Performance_Category",
            hover_name="Product Name",
            title="Revenue Contribution vs Profit Contribution",
            size="Total_Sales",
            size_max=35
        )

        fig_contribution.add_shape(
            type="line",
            x0=0,
            y0=0,
            x1=100,
            y1=100,
            line=dict(
                dash="dash",
                color="#E7C77E"
            )
        )

        fig_contribution.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101827",
            height=450,
            xaxis_title="Revenue Contribution (%)",
            yaxis_title="Profit Contribution (%)"
        )

        st.plotly_chart(
            fig_contribution,
            use_container_width=True,
            key="revenue_profit_contribution_chart"
        )

        with st.expander("📋 View Product Contribution Details"):

            st.dataframe(
                contribution_df[
                    [
                        "Product Name",
                        "Revenue_Contribution_Percent",
                        "Profit_Contribution_Percent",
                        "Total_Profit",
                        "Performance_Category"
                    ]
                ].sort_values(
                    by="Profit_Contribution_Percent",
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

    # ==========================================
    # TAB 3: OVERALL PRODUCT PERFORMANCE RANKING
    # ==========================================

    with tab3:

        st.subheader("Overall Product Performance Ranking")

        st.write(
            "Products are ranked using multiple profitability "
            "and revenue performance indicators."
        )

        ranking_df = product_summary.copy()

        # Normalize performance metrics

        ranking_df["Revenue_Score"] = (
            ranking_df["Total_Sales"] /
            ranking_df["Total_Sales"].max()
        )

        ranking_df["Profit_Score"] = (
            ranking_df["Total_Profit"] /
            ranking_df["Total_Profit"].max()
        )

        ranking_df["Margin_Score"] = (
            ranking_df["Gross_Margin_Percent"] /
            ranking_df["Gross_Margin_Percent"].max()
        )

        # Calculate overall performance score

        ranking_df["Overall_Performance_Score"] = (
            ranking_df["Revenue_Score"] * 0.25 +
            ranking_df["Profit_Score"] * 0.35 +
            ranking_df["Margin_Score"] * 0.40
        ) * 100

        # Rank products

        ranking_df["Overall_Rank"] = (
            ranking_df["Overall_Performance_Score"]
            .rank(ascending=False, method="dense")
            .astype(int)
        )

        ranking_df = ranking_df.sort_values(
            by="Overall_Rank"
        )

        # Top 10 ranking chart

        fig_ranking = px.bar(
            ranking_df.head(10),
            x="Product Name",
            y="Overall_Performance_Score",
            title="Top 10 Products – Overall Performance Score",
            color="Overall_Performance_Score",
            text_auto=".2f",
            color_continuous_scale=["#78A9D1", "#E7C77E"]
        )

        fig_ranking.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101827",
            height=430,
            xaxis_title="Product Name",
            yaxis_title="Performance Score",
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            fig_ranking,
            use_container_width=True,
            key="overall_product_performance_ranking_chart"
        )

        with st.expander("🏆 View Top 15 Performing Products"):

            st.dataframe(
                ranking_df[
                    [
                        "Overall_Rank",
                        "Product Name",
                        "Total_Sales",
                        "Total_Profit",
                        "Gross_Margin_Percent",
                        "Overall_Performance_Score"
                    ]
                ].head(15),
                use_container_width=True,
                hide_index=True
            )

# ==========================================
# PREVIOUS / NEXT PAGE NAVIGATION
# ==========================================

def go_to_previous():
    index = pages.index(st.session_state.selected_page)
    if index > 0:
        st.session_state.selected_page = pages[index - 1]
        st.session_state.reset_scroll = True


def go_to_next():
    index = pages.index(st.session_state.selected_page)
    if index < len(pages) - 1:
        st.session_state.selected_page = pages[index + 1]
        st.session_state.reset_scroll = True
        
st.divider()

nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])

with nav_col1:
    if current_index > 0:
        st.button(
            "⬅ Previous Page",
            on_click=go_to_previous
        )

with nav_col3:
    if current_index < len(pages) - 1:
        st.button(
            "Next Page ➡",
            on_click=go_to_next
        )

# ==========================================
# RESET SCROLL AFTER PAGE NAVIGATION
# ==========================================

if st.session_state.get("reset_scroll", False):

    components.html(
        """
        <script>
            function resetPageScroll() {
                const doc = window.parent.document;

                doc.documentElement.scrollTop = 0;
                doc.body.scrollTop = 0;

                const elements = doc.querySelectorAll("*");

                elements.forEach(element => {
                    if (element.scrollHeight > element.clientHeight) {
                        element.scrollTop = 0;
                    }
                });
            }

            resetPageScroll();
            setTimeout(resetPageScroll, 300);
            setTimeout(resetPageScroll, 800);
        </script>
        """,
        height=1,
        width=1
    )

    st.session_state.reset_scroll = False
# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center style='color:#AAB6C8;'>"
    "NASSAU CANDY DISTRIBUTOR | PROFITABILITY INTELLIGENCE"
    "<br>Data Analytics Project"
    "</center>",
    unsafe_allow_html=True
)