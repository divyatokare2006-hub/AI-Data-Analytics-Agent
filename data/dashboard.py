import os

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from langchain_ollama import ChatOllama


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Data Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_currency(value):
    """Format a number as Indian Rupees."""
    return f"₹{value:,.0f}"


def load_dataframe(uploaded_file=None):
    """
    Load CSV data either from an uploaded file
    or from the default project dataset.
    """

    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
        except Exception as e:
            st.error(f"Could not read the uploaded CSV file: {e}")
            st.stop()

    else:
        default_path = os.path.join(
            "data",
            "sales_data.csv"
        )

        if not os.path.exists(default_path):
            st.error(
                "Default dataset not found.\n\n"
                "Expected file:\n"
                "data/sales_data.csv\n\n"
                "Please upload a CSV file from the sidebar."
            )
            st.stop()

        try:
            data = pd.read_csv(default_path)
        except Exception as e:
            st.error(f"Could not read the default CSV file: {e}")
            st.stop()

    # --------------------------------------------------------
    # Required columns
    # --------------------------------------------------------

    required_columns = [
        "Date",
        "Product",
        "Category",
        "Region",
        "Quantity",
        "Price"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        st.error(
            "The CSV file is missing these required columns:\n\n"
            + ", ".join(missing_columns)
        )
        st.stop()

    # --------------------------------------------------------
    # Data type conversion
    # --------------------------------------------------------

    data["Date"] = pd.to_datetime(
        data["Date"],
        errors="coerce"
    )

    data["Quantity"] = pd.to_numeric(
        data["Quantity"],
        errors="coerce"
    )

    data["Price"] = pd.to_numeric(
        data["Price"],
        errors="coerce"
    )

    # --------------------------------------------------------
    # Remove invalid rows
    # --------------------------------------------------------

    data = data.dropna(
        subset=[
            "Date",
            "Product",
            "Category",
            "Region",
            "Quantity",
            "Price"
        ]
    ).copy()

    if data.empty:
        st.error("The dataset contains no valid rows.")
        st.stop()

    # --------------------------------------------------------
    # Calculate revenue
    # --------------------------------------------------------

    data["Revenue"] = (
        data["Quantity"] * data["Price"]
    )

    return data


def create_report(data):
    """Generate a complete text-based sales report."""

    if data.empty:
        return "No data available."

    total_revenue = data["Revenue"].sum()
    total_quantity = data["Quantity"].sum()

    product_revenue = (
        data.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    product_quantity = (
        data.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    region_revenue = (
        data.groupby("Region")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    region_quantity = (
        data.groupby("Region")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    category_revenue = (
        data.groupby("Category")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    category_quantity = (
        data.groupby("Category")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    monthly_revenue = (
        data.groupby(
            data["Date"].dt.to_period("M")
        )["Revenue"]
        .sum()
        .sort_index()
    )

    best_product = product_revenue.index[0]
    best_product_revenue = product_revenue.iloc[0]

    best_quantity_product = product_quantity.index[0]
    best_quantity = product_quantity.iloc[0]

    best_region = region_revenue.index[0]
    best_region_revenue = region_revenue.iloc[0]

    best_category = category_revenue.index[0]
    best_category_revenue = category_revenue.iloc[0]

    best_month = monthly_revenue.index[monthly_revenue.argmax()]
    best_month_revenue = monthly_revenue.max()

    lowest_product = product_revenue.index[-1]
    lowest_region = region_revenue.index[-1]

    lines = []

    lines.append("AI DATA ANALYTICS - FULL SALES REPORT")
    lines.append("=" * 65)

    # --------------------------------------------------------
    # Overview
    # --------------------------------------------------------

    lines.append("\n1. OVERVIEW")
    lines.append("-" * 65)

    lines.append(
        f"Total Revenue: {format_currency(total_revenue)}"
    )

    lines.append(
        f"Total Quantity Sold: {int(total_quantity)} units"
    )

    lines.append(
        f"Number of Products: {data['Product'].nunique()}"
    )

    lines.append(
        f"Number of Regions: {data['Region'].nunique()}"
    )

    lines.append(
        f"Number of Categories: {data['Category'].nunique()}"
    )

    # --------------------------------------------------------
    # Product analysis
    # --------------------------------------------------------

    lines.append("\n2. PRODUCT-WISE ANALYSIS")
    lines.append("-" * 65)

    for product in product_revenue.index:
        lines.append(
            f"{product}: "
            f"{int(product_quantity[product])} units | "
            f"{format_currency(product_revenue[product])}"
        )

    # --------------------------------------------------------
    # Region analysis
    # --------------------------------------------------------

    lines.append("\n3. REGION-WISE ANALYSIS")
    lines.append("-" * 65)

    for region in region_revenue.index:
        lines.append(
            f"{region}: "
            f"{int(region_quantity[region])} units | "
            f"{format_currency(region_revenue[region])}"
        )

    # --------------------------------------------------------
    # Category analysis
    # --------------------------------------------------------

    lines.append("\n4. CATEGORY-WISE ANALYSIS")
    lines.append("-" * 65)

    for category in category_revenue.index:
        lines.append(
            f"{category}: "
            f"{int(category_quantity[category])} units | "
            f"{format_currency(category_revenue[category])}"
        )

    # --------------------------------------------------------
    # Monthly revenue
    # --------------------------------------------------------

    lines.append("\n5. MONTHLY REVENUE")
    lines.append("-" * 65)

    for month, revenue in monthly_revenue.items():
        lines.append(
            f"{str(month)}: "
            f"{format_currency(revenue)}"
        )

    # --------------------------------------------------------
    # Key insights
    # --------------------------------------------------------

    lines.append("\n6. KEY INSIGHTS")
    lines.append("-" * 65)

    lines.append(
        f"• {best_product} generated the highest "
        f"product revenue: "
        f"{format_currency(best_product_revenue)}."
    )

    lines.append(
        f"• {best_quantity_product} had the highest "
        f"quantity sold: {int(best_quantity)} units."
    )

    lines.append(
        f"• {best_region} was the best-performing "
        f"region: {format_currency(best_region_revenue)}."
    )

    lines.append(
        f"• {best_category} generated the highest "
        f"category revenue: "
        f"{format_currency(best_category_revenue)}."
    )

    lines.append(
        f"• {best_month} had the highest revenue: "
        f"{format_currency(best_month_revenue)}."
    )

    # --------------------------------------------------------
    # Recommendations
    # --------------------------------------------------------

    lines.append("\n7. BUSINESS RECOMMENDATIONS")
    lines.append("-" * 65)

    lines.append(
        f"• Focus on {best_product}, which generated "
        f"the highest product revenue."
    )

    lines.append(
        f"• Maintain strong sales activity in "
        f"the {best_region} region."
    )

    lines.append(
        f"• Continue supporting the "
        f"{best_category} category."
    )

    lines.append(
        f"• Review the performance of "
        f"{lowest_product} for possible improvement."
    )

    lines.append(
        f"• Investigate the {lowest_region} region "
        f"for growth opportunities."
    )

    lines.append("\n" + "=" * 65)

    return "\n".join(lines)


# ============================================================
# LOAD DATA
# ============================================================

st.sidebar.header("📂 Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload a CSV file",
    type=["csv"],
    help=(
        "CSV must contain: Date, Product, Category, "
        "Region, Quantity and Price."
    )
)

df = load_dataframe(uploaded_file)


# ============================================================
# OLLAMA MODEL
# ============================================================

@st.cache_resource
def load_ai_model():

    try:
        return ChatOllama(
            model="llama3.2",
            temperature=0
        )

    except Exception as e:
        st.error(
            f"Could not initialize Ollama: {e}"
        )
        return None


llm = load_ai_model()


# ============================================================
# TITLE
# ============================================================

st.title("📊 AI Data Analytics Dashboard")

st.caption(
    "Python • Pandas • Matplotlib • Streamlit • "
    "Ollama • Llama 3.2"
)

st.divider()


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.header("🔎 Filters")

products = (
    ["All"]
    + sorted(
        df["Product"]
        .astype(str)
        .unique()
        .tolist()
    )
)

categories = (
    ["All"]
    + sorted(
        df["Category"]
        .astype(str)
        .unique()
        .tolist()
    )
)

regions = (
    ["All"]
    + sorted(
        df["Region"]
        .astype(str)
        .unique()
        .tolist()
    )
)

selected_product = st.sidebar.selectbox(
    "Product",
    products
)

selected_category = st.sidebar.selectbox(
    "Category",
    categories
)

selected_region = st.sidebar.selectbox(
    "Region",
    regions
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df.copy()

if selected_product != "All":

    filtered_df = filtered_df[
        filtered_df["Product"].astype(str)
        == selected_product
    ]

if selected_category != "All":

    filtered_df = filtered_df[
        filtered_df["Category"].astype(str)
        == selected_category
    ]

if selected_region != "All":

    filtered_df = filtered_df[
        filtered_df["Region"].astype(str)
        == selected_region
    ]


# ============================================================
# EMPTY DATA CHECK
# ============================================================

if filtered_df.empty:

    st.warning(
        "⚠️ No data matches the selected filters."
    )

    st.stop()


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_revenue = filtered_df["Revenue"].sum()

total_quantity = filtered_df["Quantity"].sum()

product_revenue = (
    filtered_df.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

region_revenue = (
    filtered_df.groupby("Region")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

category_revenue = (
    filtered_df.groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

top_product = product_revenue.index[0]

best_region = region_revenue.index[0]

best_category = category_revenue.index[0]


# ============================================================
# KPI CARDS
# ============================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "💰 Total Revenue",
        format_currency(total_revenue)
    )

with col2:

    st.metric(
        "📦 Total Quantity",
        f"{int(total_quantity)} units"
    )

with col3:

    st.metric(
        "🏆 Top Product",
        str(top_product)
    )

with col4:

    st.metric(
        "🌎 Best Region",
        str(best_region)
    )


st.divider()


# ============================================================
# AI QUESTION BOX
# ============================================================

st.subheader("🤖 Ask Your Data")

question = st.text_input(
    "Ask a question about your sales data:",
    placeholder=(
        "Example: Which product generated the highest revenue?"
    )
)

analyze_clicked = st.button(
    "🔍 Analyze"
)


if analyze_clicked:

    if not question.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        question_lower = (
            question.lower()
            .strip()
        )

        # ====================================================
        # TOTAL REVENUE
        # ====================================================

        if "total revenue" in question_lower:

            st.success(
                f"The total revenue is "
                f"{format_currency(total_revenue)}."
            )


        # ====================================================
        # TOTAL QUANTITY
        # ====================================================

        elif (
            "total quantity" in question_lower
            or "total units" in question_lower
            or "total items sold" in question_lower
        ):

            st.success(
                f"The total quantity sold is "
                f"{int(total_quantity)} units."
            )


        # ====================================================
        # HIGHEST QUANTITY PRODUCT
        # ====================================================

        elif (
            "highest quantity" in question_lower
            or "most quantity" in question_lower
            or "sold the most" in question_lower
            or "most units" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            product = result.index[0]
            quantity = result.iloc[0]

            st.success(
                f"{product} has the highest quantity sold, "
                f"with {int(quantity)} units."
            )


        # ====================================================
        # HIGHEST REVENUE PRODUCT
        # ====================================================

        elif (
            (
                "highest revenue" in question_lower
                or "most revenue" in question_lower
            )
            and "product" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            product = result.index[0]
            revenue = result.iloc[0]

            st.success(
                f"The product with the highest revenue is "
                f"{product}, with "
                f"{format_currency(revenue)}."
            )


        # ====================================================
        # BEST REGION
        # ====================================================

        elif (
            "best region" in question_lower
            or "region performed best" in question_lower
            or "best performing region" in question_lower
            or "best-performing region" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            region = result.index[0]
            revenue = result.iloc[0]

            st.success(
                f"The best-performing region is "
                f"{region}, with "
                f"{format_currency(revenue)} revenue."
            )


        # ====================================================
        # REVENUE BY REGION
        # ====================================================

        elif (
            "revenue by region" in question_lower
            or "show revenue by region" in question_lower
            or "region revenue" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            st.write("### 💰 Revenue by Region")

            region_table = (
                result
                .rename("Revenue")
                .reset_index()
            )

            st.dataframe(
                region_table,
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(
                figsize=(8, 4)
            )

            result.plot(
                kind="bar",
                ax=ax
            )

            ax.set_title(
                "Revenue by Region"
            )

            ax.set_xlabel(
                "Region"
            )

            ax.set_ylabel(
                "Revenue (₹)"
            )

            ax.tick_params(
                axis="x",
                rotation=0
            )

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

            st.success(
                f"{result.index[0]} is the "
                f"highest-revenue region."
            )


        # ====================================================
        # QUANTITY BY PRODUCT
        # ====================================================

        elif (
            "quantity by product" in question_lower
            or "show quantity by product" in question_lower
            or "quantity for each product" in question_lower
            or "units by product" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            st.write(
                "### 📦 Quantity by Product"
            )

            st.dataframe(
                result
                .rename("Quantity")
                .reset_index(),
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(
                figsize=(8, 4)
            )

            result.plot(
                kind="bar",
                ax=ax
            )

            ax.set_title(
                "Quantity Sold by Product"
            )

            ax.set_xlabel(
                "Product"
            )

            ax.set_ylabel(
                "Quantity"
            )

            ax.tick_params(
                axis="x",
                rotation=0
            )

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

            st.success(
                f"{result.index[0]} has the highest "
                f"quantity sold with "
                f"{int(result.iloc[0])} units."
            )


        # ====================================================
        # REVENUE BY CATEGORY
        # ====================================================

        elif (
            "revenue by category" in question_lower
            or "show revenue by category" in question_lower
            or "category revenue" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            st.write(
                "### 🏷️ Revenue by Category"
            )

            st.dataframe(
                result
                .rename("Revenue")
                .reset_index(),
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(
                figsize=(8, 4)
            )

            result.plot(
                kind="bar",
                ax=ax
            )

            ax.set_title(
                "Revenue by Category"
            )

            ax.set_xlabel(
                "Category"
            )

            ax.set_ylabel(
                "Revenue (₹)"
            )

            ax.tick_params(
                axis="x",
                rotation=0
            )

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

            st.success(
                f"{result.index[0]} generated the "
                f"highest category revenue: "
                f"{format_currency(result.iloc[0])}."
            )


        # ====================================================
        # MONTHLY REVENUE
        # ====================================================

        elif (
            "monthly revenue" in question_lower
            or "revenue by month" in question_lower
            or "show monthly revenue" in question_lower
            or "monthly sales" in question_lower
            or "sales by month" in question_lower
        ):

            result = (
                filtered_df
                .groupby(
                    filtered_df["Date"].dt.to_period("M")
                )["Revenue"]
                .sum()
                .sort_index()
            )

            st.write(
                "### 📅 Monthly Revenue"
            )

            monthly_table = (
                result
                .rename("Revenue")
                .reset_index()
            )

            monthly_table["Date"] = (
                monthly_table["Date"]
                .astype(str)
            )

            monthly_table = monthly_table.rename(
                columns={
                    "Date": "Month"
                }
            )

            st.dataframe(
                monthly_table,
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(
                figsize=(8, 4)
            )

            result.plot(
                kind="line",
                marker="o",
                ax=ax
            )

            ax.set_title(
                "Monthly Revenue"
            )

            ax.set_xlabel(
                "Month"
            )

            ax.set_ylabel(
                "Revenue (₹)"
            )

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

            best_month = result.idxmax()

            st.success(
                f"The highest revenue was generated in "
                f"{best_month}, with "
                f"{format_currency(result.max())}."
            )


        # ====================================================
        # AVERAGE PRICE
        # ====================================================

        elif (
            "average price" in question_lower
            or "mean price" in question_lower
        ):

            average_price = (
                filtered_df["Price"].mean()
            )

            st.success(
                f"The average product price is "
                f"{format_currency(average_price)}."
            )


        # ====================================================
        # TOP 3 PRODUCTS BY REVENUE
        # ====================================================

        elif (
            "top 3" in question_lower
            and "product" in question_lower
            and "revenue" in question_lower
        ):

            result = (
                filtered_df
                .groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
                .head(3)
            )

            st.write(
                "### 🥇 Top 3 Products by Revenue"
            )

            st.dataframe(
                result
                .rename("Revenue")
                .reset_index(),
                use_container_width=True,
                hide_index=True
            )

            st.success(
                "The top 3 products by revenue "
                "are shown above."
            )


        # ====================================================
        # TOP 3 PRODUCTS BY QUANTITY
        # ====================================================

        elif (
            "top 3" in question_lower
            and "product" in question_lower
            and (
                "quantity" in question_lower
                or "units" in question_lower
            )
        ):

            result = (
                filtered_df
                .groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
                .head(3)
            )

            st.write(
                "### 🥇 Top 3 Products by Quantity"
            )

            st.dataframe(
                result
                .rename("Quantity")
                .reset_index(),
                use_container_width=True,
                hide_index=True
            )

            st.success(
                "The top 3 products by quantity "
                "are shown above."
            )


        # ====================================================
        # IMPORTANT INSIGHTS
        # ====================================================

        elif (
            "5 important insights" in question_lower
            or "5 insights" in question_lower
            or "important insights" in question_lower
            or "key insights" in question_lower
            or "business insights" in question_lower
        ):

            product_revenue = (
                filtered_df
                .groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            product_quantity = (
                filtered_df
                .groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            region_revenue = (
                filtered_df
                .groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            category_revenue = (
                filtered_df
                .groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            monthly_revenue = (
                filtered_df
                .groupby(
                    filtered_df["Date"].dt.to_period("M")
                )["Revenue"]
                .sum()
            )

            st.write(
                "### 💡 Key Business Insights"
            )

            st.write(
                f"**1. Top Revenue Product:** "
                f"{product_revenue.index[0]} — "
                f"{format_currency(product_revenue.iloc[0])}"
            )

            st.write(
                f"**2. Top Quantity Product:** "
                f"{product_quantity.index[0]} — "
                f"{int(product_quantity.iloc[0])} units"
            )

            st.write(
                f"**3. Best Region:** "
                f"{region_revenue.index[0]} — "
                f"{format_currency(region_revenue.iloc[0])}"
            )

            st.write(
                f"**4. Best Category:** "
                f"{category_revenue.index[0]} — "
                f"{format_currency(category_revenue.iloc[0])}"
            )

            st.write(
                f"**5. Best Month:** "
                f"{monthly_revenue.idxmax()} — "
                f"{format_currency(monthly_revenue.max())}"
            )


        # ====================================================
        # BUSINESS RECOMMENDATIONS
        # ====================================================

        elif (
            "recommendation" in question_lower
            or "recommendations" in question_lower
            or "business recommendation" in question_lower
            or "suggestions" in question_lower
            or "what should we do" in question_lower
        ):

            product_revenue = (
                filtered_df
                .groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            region_revenue = (
                filtered_df
                .groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            category_revenue = (
                filtered_df
                .groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            best_product = product_revenue.index[0]
            lowest_product = product_revenue.index[-1]

            best_region = region_revenue.index[0]
            lowest_region = region_revenue.index[-1]

            best_category = category_revenue.index[0]

            st.write(
                "### 💼 Business Recommendations"
            )

            st.write(
                f"**1. Focus on {best_product}.** "
                f"It generated the highest product revenue."
            )

            st.write(
                f"**2. Maintain strong sales in "
                f"{best_region}.** "
                f"It is the strongest region by revenue."
            )

            st.write(
                f"**3. Continue supporting "
                f"{best_category}.** "
                f"It generated the highest category revenue."
            )

            st.write(
                f"**4. Review {lowest_product}.** "
                f"It is the lowest-revenue product."
            )

            st.write(
                f"**5. Investigate {lowest_region}.** "
                f"It is the lowest-revenue region."
            )


        # ====================================================
        # FULL REPORT
        # ====================================================

        elif (
            "generate full report" in question_lower
            or "full report" in question_lower
            or "complete report" in question_lower
        ):

            report = create_report(
                filtered_df
            )

            st.write(
                "### 📄 Full Sales Report"
            )

            st.text_area(
                "Generated Report",
                report,
                height=600
            )

            st.download_button(
                label="⬇️ Download Full Report",
                data=report,
                file_name="full_sales_report.txt",
                mime="text/plain"
            )


        # ====================================================
        # GENERAL AI QUESTION
        # ====================================================

        else:

            if llm is None:

                st.error(
                    "Ollama could not be initialized. "
                    "Make sure Ollama is installed and "
                    "the llama3.2 model is available."
                )

            else:

                # Limit data sent to the local model
                data_for_ai = filtered_df.copy()

                if len(data_for_ai) > 50:
                    data_for_ai = (
                        data_for_ai.head(50)
                    )

                summary = f"""
DATASET INFORMATION

Columns:
{list(filtered_df.columns)}

Number of rows:
{len(filtered_df)}

Total Revenue:
{format_currency(filtered_df["Revenue"].sum())}

Total Quantity:
{int(filtered_df["Quantity"].sum())}

DATA SAMPLE:
{data_for_ai.to_string(index=False)}
"""

                prompt = f"""
You are an AI Data Analytics Assistant.

Answer the user's question using ONLY the
information provided in the dataset information.

{summary}

USER QUESTION:
{question}

RULES:
1. Do not invent data.
2. Do not invent numbers.
3. Do not use outside information.
4. If the available sample is insufficient,
   clearly say that the available data is insufficient.
5. Keep the answer clear and simple.
6. When possible, explain the calculation briefly.
"""

                try:

                    with st.spinner(
                        "🤖 Analyzing your question..."
                    ):

                        response = llm.invoke(
                            prompt
                        )

                    st.success(
                        response.content
                    )

                except Exception as e:

                    st.error(
                        "AI request failed."
                    )

                    st.code(
                        str(e)
                    )

                    st.info(
                        "Check that Ollama is running "
                        "and that the llama3.2 model "
                        "is installed."
                    )


# ============================================================
# MAIN DASHBOARD
# ============================================================

st.divider()

st.subheader(
    "📈 Sales Overview"
)


# ============================================================
# REVENUE BY REGION
# ============================================================

region_revenue = (
    filtered_df
    .groupby("Region")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

col1, col2 = st.columns(2)

with col1:

    st.write(
        "### 💰 Revenue by Region"
    )

    fig1, ax1 = plt.subplots(
        figsize=(7, 4)
    )

    region_revenue.plot(
        kind="bar",
        ax=ax1
    )

    ax1.set_xlabel(
        "Region"
    )

    ax1.set_ylabel(
        "Revenue (₹)"
    )

    ax1.set_title(
        "Revenue by Region"
    )

    ax1.tick_params(
        axis="x",
        rotation=0
    )

    plt.tight_layout()

    st.pyplot(fig1)

    plt.close(fig1)


# ============================================================
# QUANTITY BY PRODUCT
# ============================================================

with col2:

    st.write(
        "### 📦 Quantity by Product"
    )

    product_quantity = (
        filtered_df
        .groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    fig2, ax2 = plt.subplots(
        figsize=(7, 4)
    )

    product_quantity.plot(
        kind="bar",
        ax=ax2
    )

    ax2.set_xlabel(
        "Product"
    )

    ax2.set_ylabel(
        "Quantity"
    )

    ax2.set_title(
        "Quantity Sold by Product"
    )

    ax2.tick_params(
        axis="x",
        rotation=0
    )

    plt.tight_layout()

    st.pyplot(fig2)

    plt.close(fig2)


# ============================================================
# REVENUE BY CATEGORY
# ============================================================

col3, col4 = st.columns(2)

with col3:

    st.write(
        "### 🏷️ Revenue by Category"
    )

    category_revenue = (
        filtered_df
        .groupby("Category")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    fig3, ax3 = plt.subplots(
        figsize=(7, 4)
    )

    category_revenue.plot(
        kind="bar",
        ax=ax3
    )

    ax3.set_xlabel(
        "Category"
    )

    ax3.set_ylabel(
        "Revenue (₹)"
    )

    ax3.set_title(
        "Revenue by Category"
    )

    ax3.tick_params(
        axis="x",
        rotation=0
    )

    plt.tight_layout()

    st.pyplot(fig3)

    plt.close(fig3)


# ============================================================
# MONTHLY REVENUE
# ============================================================

with col4:

    st.write(
        "### 📅 Monthly Revenue"
    )

    monthly_revenue = (
        filtered_df
        .groupby(
            filtered_df["Date"].dt.to_period("M")
        )["Revenue"]
        .sum()
        .sort_index()
    )

    fig4, ax4 = plt.subplots(
        figsize=(7, 4)
    )

    monthly_revenue.plot(
        kind="line",
        marker="o",
        ax=ax4
    )

    ax4.set_xlabel(
        "Month"
    )

    ax4.set_ylabel(
        "Revenue (₹)"
    )

    ax4.set_title(
        "Monthly Revenue"
    )

    plt.tight_layout()

    st.pyplot(fig4)

    plt.close(fig4)


# ============================================================
# AUTOMATIC INSIGHTS
# ============================================================

st.divider()

st.subheader(
    "💡 Automatic Insights"
)

auto_product_revenue = (
    filtered_df
    .groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

auto_region_revenue = (
    filtered_df
    .groupby("Region")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

auto_category_revenue = (
    filtered_df
    .groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

auto_monthly_revenue = (
    filtered_df
    .groupby(
        filtered_df["Date"].dt.to_period("M")
    )["Revenue"]
    .sum()
)

insight1, insight2 = st.columns(2)

with insight1:

    st.info(
        f"🏆 **Top product:** "
        f"{auto_product_revenue.index[0]} "
        f"({format_currency(auto_product_revenue.iloc[0])})"
    )

    st.info(
        f"🌎 **Best region:** "
        f"{auto_region_revenue.index[0]} "
        f"({format_currency(auto_region_revenue.iloc[0])})"
    )

with insight2:

    st.info(
        f"🏷️ **Top category:** "
        f"{auto_category_revenue.index[0]} "
        f"({format_currency(auto_category_revenue.iloc[0])})"
    )

    st.info(
        f"📅 **Best month:** "
        f"{auto_monthly_revenue.idxmax()} "
        f"({format_currency(auto_monthly_revenue.max())})"
    )


# ============================================================
# EXPORT DATA
# ============================================================

st.divider()

st.subheader(
    "📥 Export Data"
)

csv_data = filtered_df.to_csv(
    index=False
)

st.download_button(
    label="⬇️ Download Filtered CSV",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)


# ============================================================
# DATA TABLE
# ============================================================

st.subheader(
    "📋 Sales Data"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "AI Data Analytics Agent | "
    "Python • Pandas • Matplotlib • Streamlit • "
    "Ollama • Llama 3.2"
)