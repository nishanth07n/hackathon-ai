import pandas as pd
import sqlite3


# -------------------------------
# Load Dataset
# -------------------------------

file_path = "extended_fmcg_demand_forecasting.csv"

df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")


# -------------------------------
# Create SQL Database
# -------------------------------

connection = sqlite3.connect("fmcg_database.db")

df.to_sql(
    "sales_data",
    connection,
    if_exists="replace",
    index=False
)

print("Database Created Successfully!")


# -------------------------------
# AI Assistant Logic
# -------------------------------

def generate_response(question):

    question = question.lower()


    # --------------------------------
    # Promotion Impact by Location
    # Example:
    # Did promotion improve sales in Urban location?
    # --------------------------------

    if ("promotion" in question or "campaign" in question) and (
        "location" in question or "urban" in question or "store" in question
    ):

        query = """
        SELECT
            Promotion,
            AVG(Sales_Volume) AS Average_Sales
        FROM sales_data
        WHERE Store_Location = 'Urban'
        GROUP BY Promotion;
        """

        result = pd.read_sql_query(query, connection)

        return (
            "Promotion impact analysis for Urban location:\n\n"
            + result.to_string(index=False)
        )



    # --------------------------------
    # Highest Sales Location
    # --------------------------------

    elif "location" in question or "store" in question:

        query = """
        SELECT
            Store_Location,
            SUM(Sales_Volume) AS Total_Sales
        FROM sales_data
        GROUP BY Store_Location
        ORDER BY Total_Sales DESC
        LIMIT 1;
        """

        result = pd.read_sql_query(query, connection)

        location = result.iloc[0]["Store_Location"]
        sales = result.iloc[0]["Total_Sales"]

        return (
            f"The {location} location generated the highest sales "
            f"with {sales:,} units sold."
        )



    # --------------------------------
    # Highest Sales Category
    # --------------------------------

    elif "highest sales" in question or "best selling" in question:

        query = """
        SELECT 
            Product_Category,
            SUM(Sales_Volume) AS Total_Sales
        FROM sales_data
        GROUP BY Product_Category
        ORDER BY Total_Sales DESC
        LIMIT 1;
        """

        result = pd.read_sql_query(query, connection)

        category = result.iloc[0]["Product_Category"]
        sales = result.iloc[0]["Total_Sales"]

        return (
            f"The {category} category generated the highest sales "
            f"with {sales:,} units sold."
        )



    # --------------------------------
    # Promotion Effectiveness
    # --------------------------------

    elif "promotion" in question or "campaign" in question:

        query = """
        SELECT
            Promotion,
            AVG(Sales_Volume) AS Average_Sales
        FROM sales_data
        GROUP BY Promotion;
        """

        result = pd.read_sql_query(query, connection)

        return (
            "Promotion effectiveness analysis:\n\n"
            + result.to_string(index=False)
        )



    # --------------------------------
    # Inventory Analysis
    # --------------------------------

    elif "inventory" in question or "stock" in question:

        query = """
        SELECT
            Product_Category,
            AVG(Stock_Level) AS Average_Stock
        FROM sales_data
        GROUP BY Product_Category
        ORDER BY Average_Stock ASC
        LIMIT 1;
        """

        result = pd.read_sql_query(query, connection)

        category = result.iloc[0]["Product_Category"]
        stock = result.iloc[0]["Average_Stock"]

        return (
            f"The {category} category has the lowest average stock level "
            f"of {stock:.2f} units and may require inventory monitoring."
        )



    else:

        return "Sorry, I cannot analyze this question yet."



# -------------------------------
# User Interaction
# -------------------------------

while True:

    user_question = input("\nAsk your business question: ")

    if user_question.lower() == "exit":
        break

    answer = generate_response(user_question)

    print("\nAI Analysis Result:")
    print(answer)



connection.close()