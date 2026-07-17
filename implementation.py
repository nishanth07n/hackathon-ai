import pandas as pd
import sqlite3


# ==================================================
# LOAD DATASET
# ==================================================

file_path = "extended_fmcg_demand_forecasting.csv"

df = pd.read_csv(file_path)

print("Dataset Loaded Successfully")


# ==================================================
# CREATE DATABASE
# ==================================================

connection = sqlite3.connect("fmcg_database.db")


df.to_sql(
    "sales_data",
    connection,
    if_exists="replace",
    index=False
)


print("FMCG Database Created Successfully")



# ==================================================
# AI FMCG ANALYTICAL ASSISTANT
# ==================================================


def generate_response(question):

    question = question.lower()



    # ==================================================
    # PROMOTION + INVENTORY ANALYSIS
    # (Must come before promotion check)
    # ==================================================

    if (
        ("inventory" in question or "stock" in question)
        and
        ("promotion" in question or "campaign" in question)
    ):


        query = """

        SELECT

        Product_Category,

        AVG(Stock_Level) AS Average_Stock


        FROM sales_data


        WHERE Promotion = 1


        GROUP BY Product_Category


        ORDER BY Average_Stock ASC;


        """


        result = pd.read_sql_query(query, connection)


        category = result.iloc[0]



        return f"""

========== Promotion Inventory Analysis ==========


Category with lowest inventory during promotions:


{category['Product_Category']}



Average Stock Level:


{category['Average_Stock']:.2f} units



Business Insight:

This category experienced inventory reduction
during promotional periods.



Recommendation:

Maintain sufficient inventory levels before
future campaigns to avoid stock shortages.


"""



    # ==================================================
    # PROMOTION EFFECTIVENESS
    # ==================================================

    elif (
        "promotion" in question
        or
        "campaign" in question
    ):


        query = """

        SELECT

        Promotion,

        AVG(Sales_Volume) AS Average_Sales


        FROM sales_data


        GROUP BY Promotion;


        """


        result = pd.read_sql_query(query, connection)



        promotion_sales = result[
            result["Promotion"] == 1
        ]["Average_Sales"].values[0]


        normal_sales = result[
            result["Promotion"] == 0
        ]["Average_Sales"].values[0]



        improvement = (
            (promotion_sales - normal_sales)
            /
            normal_sales
        ) * 100



        impact = (
            "positive"
            if improvement > 0
            else "negative"
        )



        return f"""

========== Promotion Effectiveness Analysis ==========


Average Sales Without Promotion:

{normal_sales:.2f} units



Average Sales With Promotion:

{promotion_sales:.2f} units



Business Insight:

Promotional campaigns had a {impact} impact.



Sales Change:

{improvement:.2f}%



Recommendation:

Continue promotions in segments where they
create measurable sales improvement.

Further analyze regional campaign performance.


"""



    # ==================================================
    # REGION SALES ANALYSIS
    # ==================================================

    elif (
        "region" in question
        or
        "south" in question
    ):


        query = """

        SELECT

        Region,

        SUM(Sales_Volume) AS Total_Sales


        FROM sales_data


        GROUP BY Region


        ORDER BY Total_Sales DESC;


        """


        result = pd.read_sql_query(query, connection)



        best = result.iloc[0]



        return f"""

========== Regional Sales Analysis ==========


Highest Performing Region:

{best['Region']}



Total Sales:

{best['Total_Sales']:,} units



Regional Comparison:


{result.to_string(index=False)}



Business Recommendation:

Focus marketing investments on high-performing
regions and identify growth opportunities.


"""



    # ==================================================
    # PRODUCT CATEGORY ANALYSIS
    # ==================================================

    elif (
        "category" in question
        or
        "best selling" in question
        or
        "product" in question
    ):


        query = """

        SELECT

        Product_Category,

        SUM(Sales_Volume) AS Total_Sales


        FROM sales_data


        GROUP BY Product_Category


        ORDER BY Total_Sales DESC;


        """


        result = pd.read_sql_query(query, connection)



        top = result.iloc[0]



        return f"""

========== Product Category Analysis ==========


Best Performing Category:

{top['Product_Category']}



Sales Generated:

{top['Total_Sales']:,} units



Category Ranking:


{result.to_string(index=False)}



Business Insight:

This category contributes the maximum sales
volume and should receive priority.


"""



    # ==================================================
    # INVENTORY ANALYSIS
    # ==================================================

    elif (
        "inventory" in question
        or
        "stock" in question
    ):


        query = """

        SELECT

        Product_Category,

        AVG(Stock_Level) AS Average_Stock


        FROM sales_data


        GROUP BY Product_Category


        ORDER BY Average_Stock ASC;


        """


        result = pd.read_sql_query(query, connection)



        risk = result.iloc[0]



        return f"""

========== Inventory Risk Analysis ==========


Category Requiring Attention:

{risk['Product_Category']}



Average Stock Level:

{risk['Average_Stock']:.2f} units



Business Recommendation:

Monitor inventory and plan replenishment
to avoid stock shortages.


"""



    # ==================================================
    # STORE PERFORMANCE
    # ==================================================

    elif (
        "store" in question
        or
        "location" in question
    ):


        query = """

        SELECT

        Store_Location,

        SUM(Sales_Volume) AS Total_Sales


        FROM sales_data


        GROUP BY Store_Location


        ORDER BY Total_Sales DESC;


        """


        result = pd.read_sql_query(query, connection)



        best = result.iloc[0]



        return f"""

========== Store Performance Analysis ==========


Best Performing Location:

{best['Store_Location']}



Sales:

{best['Total_Sales']:,} units



Store Comparison:


{result.to_string(index=False)}



Business Insight:

Location-based strategies can improve
sales performance.


"""



    # ==================================================
    # SUMMARY
    # ==================================================

    elif (
        "summary" in question
        or
        "overview" in question
    ):


        query = """

        SELECT

        SUM(Sales_Volume) AS Total_Sales,

        COUNT(DISTINCT Product_Category)
        AS Categories


        FROM sales_data;


        """


        result = pd.read_sql_query(query, connection)


        return f"""

========== FMCG Executive Summary ==========


Total Sales:

{result.iloc[0]['Total_Sales']:,} units



Product Categories:

{result.iloc[0]['Categories']}



Available Analysis:

- Promotion effectiveness
- Inventory monitoring
- Regional sales
- Product performance
- Store analysis


"""



    # ==================================================
    # UNKNOWN QUESTIONS
    # ==================================================

    else:


        return """

I could not understand the business question.


Try asking:

1. Did promotion improve sales?
2. Which categories saw inventory reduction during promotions?
3. Which region has highest sales?
4. Which product category performs best?
5. Which category has low inventory?
6. Give me business summary.


"""



# ==================================================
# USER INTERFACE
# ==================================================


print("\nAI FMCG Business Analytics Assistant Ready")


while True:


    question = input(
        "\nAsk your business question: "
    )


    if question.lower() == "exit":

        print("Assistant Closed")

        break


    response = generate_response(question)


    print("\nAI Analysis Result:")

    print(response)



connection.close()