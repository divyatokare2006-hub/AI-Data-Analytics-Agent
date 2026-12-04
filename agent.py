import pandas as pd
import matplotlib.pyplot as plt
from langchain_ollama import ChatOllama
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("data/sales_data.csv")

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Create output folder
os.makedirs("output", exist_ok=True)


# ==========================================
# 2. CONNECT TO LOCAL AI
# ==========================================

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


# ==========================================
# 3. WELCOME MESSAGE
# ==========================================

print("=" * 60)
print("              AI DATA ANALYTICS AGENT")
print("=" * 60)
print("Your dataset has been loaded successfully.")
print("Charts and reports are saved in the 'output' folder.")
print("Type 'exit' to close the program.")


# ==========================================
# 4. MAIN LOOP
# ==========================================

while True:

    question = input("\nAsk your data question: ")

    if question.lower().strip() == "exit":
        print("\nGoodbye!")
        break

    question_lower = question.lower().strip()

    try:

        # ==========================================
        # TOTAL REVENUE
        # ==========================================

        if "total revenue" in question_lower:

            total_revenue = df["Revenue"].sum()

            print("\nAI Response:")
            print(f"The total revenue is ₹{total_revenue:,.0f}.")


        # ==========================================
        # TOTAL QUANTITY
        # ==========================================

        elif (
            "total quantity" in question_lower
            or "total units" in question_lower
            or "total items sold" in question_lower
        ):

            total_quantity = df["Quantity"].sum()

            print("\nAI Response:")
            print(
                f"The total quantity sold is {total_quantity} units."
            )


        # ==========================================
        # QUANTITY BY PRODUCT + CHART
        # ==========================================

        elif (
            "quantity by product" in question_lower
            or "quantity for each product" in question_lower
            or "show quantity" in question_lower
            or "units by product" in question_lower
            or "quantity sold by product" in question_lower
        ):

            result = (
                df.groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            print("\nQuantity Sold by Product:")
            print("-" * 35)

            for product, quantity in result.items():
                print(f"{product:<15} {quantity} units")

            print("-" * 35)

            plt.figure(figsize=(8, 5))
            result.plot(kind="bar")
            plt.title("Quantity Sold by Product")
            plt.xlabel("Product")
            plt.ylabel("Quantity Sold")
            plt.xticks(rotation=0)
            plt.tight_layout()

            chart_path = "output/quantity_by_product.png"
            plt.savefig(chart_path)
            plt.close()

            print(f"\nChart saved to: {chart_path}")

            print("\nAI Response:")
            print(
                "The quantity sold for each product is shown above. "
                "A bar chart has also been created."
            )


        # ==========================================
        # HIGHEST QUANTITY PRODUCT
        # ==========================================

        elif (
            "highest quantity" in question_lower
            or "most quantity" in question_lower
            or "sold the most" in question_lower
            or "most units" in question_lower
        ) and "product" in question_lower:

            result = (
                df.groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            product = result.index[0]
            quantity = result.iloc[0]

            print("\nAI Response:")
            print(
                f"The product with the highest quantity sold "
                f"is {product}, with {quantity} units."
            )


        # ==========================================
        # HIGHEST REVENUE PRODUCT
        # ==========================================

        elif (
            ("highest revenue" in question_lower
             or "most revenue" in question_lower)
            and "product" in question_lower
        ):

            result = (
                df.groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            product = result.index[0]
            revenue = result.iloc[0]

            print("\nAI Response:")
            print(
                f"The product with the highest revenue is "
                f"{product}, with ₹{revenue:,.0f}."
            )


        # ==========================================
        # REVENUE BY REGION + CHART
        # ==========================================

        elif (
            "revenue by region" in question_lower
            or "region revenue" in question_lower
            or (
                "revenue" in question_lower
                and "region" in question_lower
            )
        ):

            result = (
                df.groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            print("\nRevenue by Region:")
            print("-" * 35)

            for region, revenue in result.items():
                print(f"{region:<15} ₹{revenue:,.0f}")

            print("-" * 35)

            plt.figure(figsize=(8, 5))
            result.plot(kind="bar")
            plt.title("Revenue by Region")
            plt.xlabel("Region")
            plt.ylabel("Revenue (₹)")
            plt.xticks(rotation=0)
            plt.tight_layout()

            chart_path = "output/revenue_by_region.png"
            plt.savefig(chart_path)
            plt.close()

            best_region = result.index[0]
            best_revenue = result.iloc[0]

            print(f"\nChart saved to: {chart_path}")

            print("\nAI Response:")
            print(
                f"The {best_region} region generated the highest "
                f"revenue, with ₹{best_revenue:,.0f}."
            )


        # ==========================================
        # BEST REGION
        # ==========================================

        elif (
            "best region" in question_lower
            or "region performed best" in question_lower
            or "best-performing region" in question_lower
            or "best performing region" in question_lower
        ):

            result = (
                df.groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            region = result.index[0]
            revenue = result.iloc[0]

            print("\nAI Response:")
            print(
                f"The best-performing region is {region}, "
                f"with total revenue of ₹{revenue:,.0f}."
            )


        # ==========================================
        # REVENUE BY CATEGORY + CHART
        # ==========================================

        elif (
            "revenue by category" in question_lower
            or "category revenue" in question_lower
        ):

            result = (
                df.groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            print("\nRevenue by Category:")
            print("-" * 35)

            for category, revenue in result.items():
                print(f"{category:<20} ₹{revenue:,.0f}")

            print("-" * 35)

            plt.figure(figsize=(8, 5))
            result.plot(kind="bar")
            plt.title("Revenue by Category")
            plt.xlabel("Category")
            plt.ylabel("Revenue (₹)")
            plt.xticks(rotation=0)
            plt.tight_layout()

            chart_path = "output/revenue_by_category.png"
            plt.savefig(chart_path)
            plt.close()

            print(f"\nChart saved to: {chart_path}")

            print("\nAI Response:")
            print(
                "The revenue for each category is shown above. "
                "A bar chart has also been created."
            )


        # ==========================================
        # HIGHEST REVENUE CATEGORY
        # ==========================================

        elif (
            ("highest revenue" in question_lower
             or "most revenue" in question_lower)
            and "category" in question_lower
        ):

            result = (
                df.groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            category = result.index[0]
            revenue = result.iloc[0]

            print("\nAI Response:")
            print(
                f"The category with the highest revenue is "
                f"{category}, with ₹{revenue:,.0f}."
            )


        # ==========================================
        # MONTHLY REVENUE + CHART
        # ==========================================

        elif (
            "monthly revenue" in question_lower
            or "revenue by month" in question_lower
            or "show monthly sales" in question_lower
            or "sales by month" in question_lower
            or "show monthly revenue" in question_lower
            or "monthly sales" in question_lower
        ):

            monthly_revenue = (
                df.groupby(df["Date"].dt.to_period("M"))["Revenue"]
                .sum()
            )

            print("\nMonthly Revenue:")
            print("-" * 35)

            for month, revenue in monthly_revenue.items():
                print(f"{month}: ₹{revenue:,.0f}")

            print("-" * 35)

            plt.figure(figsize=(8, 5))
            monthly_revenue.plot(kind="line", marker="o")
            plt.title("Monthly Revenue")
            plt.xlabel("Month")
            plt.ylabel("Revenue (₹)")
            plt.xticks(rotation=0)
            plt.tight_layout()

            chart_path = "output/monthly_revenue.png"
            plt.savefig(chart_path)
            plt.close()

            best_month = monthly_revenue.idxmax()
            best_revenue = monthly_revenue.max()

            print(f"\nChart saved to: {chart_path}")

            print("\nAI Response:")
            print(
                f"The highest revenue was generated in "
                f"{best_month}, with ₹{best_revenue:,.0f}."
            )


        # ==========================================
        # AVERAGE PRICE
        # ==========================================

        elif (
            "average price" in question_lower
            or "mean price" in question_lower
        ):

            average_price = df["Price"].mean()

            print("\nAI Response:")
            print(
                f"The average product price is "
                f"₹{average_price:,.2f}."
            )


        # ==========================================
        # TOP 3 PRODUCTS BY REVENUE
        # ==========================================

        elif (
            "top 3" in question_lower
            and "product" in question_lower
            and "revenue" in question_lower
        ):

            result = (
                df.groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
                .head(3)
            )

            print("\nTop 3 Products by Revenue:")
            print("-" * 35)

            for product, revenue in result.items():
                print(f"{product:<15} ₹{revenue:,.0f}")

            print("-" * 35)

            print("\nAI Response:")
            print("The top 3 products by revenue are shown above.")


        # ==========================================
        # TOP 3 PRODUCTS BY QUANTITY
        # ==========================================

        elif (
            "top 3" in question_lower
            and "product" in question_lower
            and (
                "quantity" in question_lower
                or "units" in question_lower
            )
        ):

            result = (
                df.groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
                .head(3)
            )

            print("\nTop 3 Products by Quantity:")
            print("-" * 35)

            for product, quantity in result.items():
                print(f"{product:<15} {quantity} units")

            print("-" * 35)

            print("\nAI Response:")
            print(
                "The top 3 products by quantity sold are shown above."
            )


        # ==========================================
        # MONTH WITH HIGHEST REVENUE
        # ==========================================

        elif (
            "highest-selling month" in question_lower
            or "highest revenue month" in question_lower
            or "best month" in question_lower
            or "month had the highest revenue" in question_lower
        ):

            monthly_revenue = (
                df.groupby(df["Date"].dt.to_period("M"))["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            best_month = monthly_revenue.index[0]
            best_revenue = monthly_revenue.iloc[0]

            print("\nAI Response:")
            print(
                f"The month with the highest revenue was "
                f"{best_month}, with ₹{best_revenue:,.0f}."
            )


        # ==========================================
        # 5 IMPORTANT INSIGHTS
        # ==========================================

        elif (
            "5 important insights" in question_lower
            or "5 insights" in question_lower
            or "important insights" in question_lower
            or "business insights" in question_lower
            or "key insights" in question_lower
        ):

            product_revenue = (
                df.groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            product_quantity = (
                df.groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            region_revenue = (
                df.groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            category_revenue = (
                df.groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            monthly_revenue = (
                df.groupby(df["Date"].dt.to_period("M"))["Revenue"]
                .sum()
            )

            total_revenue = df["Revenue"].sum()
            total_quantity = df["Quantity"].sum()

            best_product = product_revenue.index[0]
            best_product_revenue = product_revenue.iloc[0]

            best_quantity_product = product_quantity.index[0]
            best_quantity = product_quantity.iloc[0]

            best_region = region_revenue.index[0]
            best_region_revenue = region_revenue.iloc[0]

            best_category = category_revenue.index[0]
            best_category_revenue = category_revenue.iloc[0]

            best_month = monthly_revenue.idxmax()
            best_month_revenue = monthly_revenue.max()

            print("\n" + "=" * 60)
            print("                 BUSINESS INSIGHTS")
            print("=" * 60)

            print(
                f"\n1. Highest Revenue Product:"
                f"\n   {best_product} generated "
                f"₹{best_product_revenue:,.0f}."
            )

            print(
                f"\n2. Best-Selling Product by Quantity:"
                f"\n   {best_quantity_product} sold "
                f"{best_quantity} units."
            )

            print(
                f"\n3. Best-Performing Region:"
                f"\n   {best_region} generated "
                f"₹{best_region_revenue:,.0f}."
            )

            print(
                f"\n4. Highest Revenue Category:"
                f"\n   {best_category} generated "
                f"₹{best_category_revenue:,.0f}."
            )

            print(
                f"\n5. Highest Revenue Month:"
                f"\n   {best_month} generated "
                f"₹{best_month_revenue:,.0f}."
            )

            print(
                f"\nOverall:"
                f"\n   Total Revenue = ₹{total_revenue:,.0f}"
                f"\n   Total Quantity = {total_quantity} units"
            )

            print("=" * 60)


        # ==========================================
        # BUSINESS RECOMMENDATIONS
        # ==========================================

        elif (
            "recommendation" in question_lower
            or "recommendations" in question_lower
            or "what should we do" in question_lower
            or "business recommendations" in question_lower
            or "suggestions" in question_lower
        ):

            product_revenue = (
                df.groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            region_revenue = (
                df.groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            category_revenue = (
                df.groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            best_product = product_revenue.index[0]
            lowest_product = product_revenue.index[-1]

            best_region = region_revenue.index[0]
            lowest_region = region_revenue.index[-1]

            best_category = category_revenue.index[0]

            print("\n" + "=" * 60)
            print("              BUSINESS RECOMMENDATIONS")
            print("=" * 60)

            print(
                f"\n1. Focus more on {best_product}."
                f"\n   It generated the highest product revenue."
            )

            print(
                f"\n2. Maintain strong activity in the {best_region} region."
                f"\n   It generated the highest regional revenue."
            )

            print(
                f"\n3. Give priority to the {best_category} category."
                f"\n   It generated the highest category revenue."
            )

            print(
                f"\n4. Review the performance of {lowest_product}."
                f"\n   It generated the lowest product revenue."
            )

            print(
                f"\n5. Investigate the {lowest_region} region."
                f"\n   It generated the lowest regional revenue."
            )

            print("=" * 60)


        # ==========================================
        # FULL SALES REPORT
        # ==========================================

        elif (
            "generate full report" in question_lower
            or "full report" in question_lower
            or "complete report" in question_lower
        ):

            # ------------------------------
            # Calculations
            # ------------------------------

            total_quantity = df["Quantity"].sum()
            total_revenue = df["Revenue"].sum()

            product_quantity = (
                df.groupby("Product")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            product_revenue = (
                df.groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            region_quantity = (
                df.groupby("Region")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            region_revenue = (
                df.groupby("Region")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            category_quantity = (
                df.groupby("Category")["Quantity"]
                .sum()
                .sort_values(ascending=False)
            )

            category_revenue = (
                df.groupby("Category")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )

            monthly_revenue = (
                df.groupby(df["Date"].dt.to_period("M"))["Revenue"]
                .sum()
            )

            best_product = product_revenue.index[0]
            best_product_revenue = product_revenue.iloc[0]

            best_quantity_product = product_quantity.index[0]
            best_quantity = product_quantity.iloc[0]

            best_region = region_revenue.index[0]
            best_region_revenue = region_revenue.iloc[0]

            best_category = category_revenue.index[0]
            best_category_revenue = category_revenue.iloc[0]

            best_month = monthly_revenue.idxmax()
            best_month_revenue = monthly_revenue.max()

            # ------------------------------
            # Display report
            # ------------------------------

            print("\n")
            print("=" * 60)
            print("                 FULL SALES REPORT")
            print("=" * 60)

            print("\n1. OVERVIEW")
            print("-" * 60)
            print(f"Total Quantity Sold : {total_quantity} units")
            print(f"Total Revenue       : ₹{total_revenue:,.0f}")
            print(f"Number of Products  : {df['Product'].nunique()}")
            print(f"Number of Regions   : {df['Region'].nunique()}")
            print(f"Number of Categories: {df['Category'].nunique()}")

            print("\n2. PRODUCT-WISE ANALYSIS")
            print("-" * 60)

            for product in product_revenue.index:
                print(
                    f"{product:<15} "
                    f"{product_quantity[product]} units | "
                    f"₹{product_revenue[product]:,.0f}"
                )

            print("\n3. REGION-WISE ANALYSIS")
            print("-" * 60)

            for region in region_revenue.index:
                print(
                    f"{region:<15} "
                    f"{region_quantity[region]} units | "
                    f"₹{region_revenue[region]:,.0f}"
                )

            print("\n4. CATEGORY-WISE ANALYSIS")
            print("-" * 60)

            for category in category_revenue.index:
                print(
                    f"{category:<20} "
                    f"{category_quantity[category]} units | "
                    f"₹{category_revenue[category]:,.0f}"
                )

            print("\n5. MONTHLY REVENUE")
            print("-" * 60)

            for month, revenue in monthly_revenue.items():
                print(f"{month}: ₹{revenue:,.0f}")

            print("\n6. KEY INSIGHTS")
            print("-" * 60)

            print(
                f"• {best_product} generated the highest product revenue "
                f"of ₹{best_product_revenue:,.0f}."
            )

            print(
                f"• {best_quantity_product} had the highest quantity sold "
                f"with {best_quantity} units."
            )

            print(
                f"• {best_region} was the best-performing region "
                f"with ₹{best_region_revenue:,.0f} revenue."
            )

            print(
                f"• {best_category} generated the highest category revenue "
                f"of ₹{best_category_revenue:,.0f}."
            )

            print(
                f"• {best_month} was the highest-revenue month "
                f"with ₹{best_month_revenue:,.0f}."
            )

            print("\n7. BUSINESS RECOMMENDATIONS")
            print("-" * 60)

            print(
                f"• Focus more on {best_product}, "
                f"which generated the highest revenue."
            )

            print(
                f"• Maintain strong sales activity in the "
                f"{best_region} region."
            )

            print(
                f"• Continue supporting the {best_category} category."
            )

            print(
                "• Review lower-performing products and regions "
                "for improvement opportunities."
            )

            print("=" * 60)

            # ------------------------------
            # Save report
            # ------------------------------

            report_path = "output/full_sales_report.txt"

            with open(report_path, "w", encoding="utf-8") as file:

                file.write("FULL SALES REPORT\n")
                file.write("=" * 60 + "\n\n")

                file.write("OVERVIEW\n")
                file.write("-" * 60 + "\n")
                file.write(
                    f"Total Quantity Sold: {total_quantity} units\n"
                )
                file.write(
                    f"Total Revenue: ₹{total_revenue:,.0f}\n\n"
                )

                file.write("PRODUCT-WISE ANALYSIS\n")
                file.write("-" * 60 + "\n")

                for product in product_revenue.index:
                    file.write(
                        f"{product}: "
                        f"{product_quantity[product]} units, "
                        f"₹{product_revenue[product]:,.0f}\n"
                    )

                file.write("\nREGION-WISE ANALYSIS\n")
                file.write("-" * 60 + "\n")

                for region in region_revenue.index:
                    file.write(
                        f"{region}: "
                        f"{region_quantity[region]} units, "
                        f"₹{region_revenue[region]:,.0f}\n"
                    )

                file.write("\nCATEGORY-WISE ANALYSIS\n")
                file.write("-" * 60 + "\n")

                for category in category_revenue.index:
                    file.write(
                        f"{category}: "
                        f"{category_quantity[category]} units, "
                        f"₹{category_revenue[category]:,.0f}\n"
                    )

                file.write("\nMONTHLY REVENUE\n")
                file.write("-" * 60 + "\n")

                for month, revenue in monthly_revenue.items():
                    file.write(
                        f"{month}: ₹{revenue:,.0f}\n"
                    )

                file.write("\nKEY INSIGHTS\n")
                file.write("-" * 60 + "\n")

                file.write(
                    f"{best_product} generated the highest "
                    f"product revenue: "
                    f"₹{best_product_revenue:,.0f}\n"
                )

                file.write(
                    f"{best_quantity_product} sold the highest "
                    f"quantity: {best_quantity} units\n"
                )

                file.write(
                    f"{best_region} was the best-performing region: "
                    f"₹{best_region_revenue:,.0f}\n"
                )

                file.write(
                    f"{best_category} generated the highest "
                    f"category revenue: "
                    f"₹{best_category_revenue:,.0f}\n"
                )

                file.write(
                    f"{best_month} had the highest revenue: "
                    f"₹{best_month_revenue:,.0f}\n"
                )

                file.write("\nBUSINESS RECOMMENDATIONS\n")
                file.write("-" * 60 + "\n")

                file.write(
                    f"Focus more on {best_product}.\n"
                )

                file.write(
                    f"Maintain strong sales activity in "
                    f"{best_region}.\n"
                )

                file.write(
                    f"Continue supporting {best_category}.\n"
                )

                file.write(
                    "Review lower-performing products and regions.\n"
                )

            print(
                f"\nFull report saved to: {report_path}"
            )


        # ==========================================
        # GENERAL AI QUESTIONS
        # ==========================================

        else:

            summary = f"""
Dataset columns:
{list(df.columns)}

Number of rows:
{len(df)}

Total quantity:
{df["Quantity"].sum()}

Total revenue:
₹{df["Revenue"].sum():,.0f}

Dataset:
{df.to_string(index=False)}
"""

            prompt = f"""
You are an AI Data Analytics Assistant.

Use the dataset information below to answer the user's question.

{summary}

User question:
{question}

Rules:
1. Use only the information in the dataset.
2. Do not invent numbers.
3. Do not change numbers.
4. Explain the answer in simple language.
"""

            response = llm.invoke(prompt)

            print("\nAI Response:")
            print(response.content)


    except Exception as e:

        print("\nAI request failed:")
        print(e)