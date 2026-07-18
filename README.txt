# FMCG AI Analytical Assistant
## OneTapp Consulting - AI Engineer Assessment Round 1


# 1. Project Overview

This project implements an AI-assisted FMCG Business Analytics Assistant that enables business users to obtain insights from structured sales data through natural language questions.

The system helps users analyze:

- Product category sales performance
- Promotion effectiveness
- Inventory risks
- Regional sales performance
- Store/location performance
- Campaign-related business impact

Instead of depending on manual dashboard analysis, users can interact with the assistant by asking business questions and receiving structured analytical responses with business recommendations.


# 2. Problem Statement

In FMCG organizations, business teams frequently require insights related to:

- Promotional campaign effectiveness
- Sales performance trends
- Product category contribution
- Inventory availability
- Store and regional comparison

Traditionally, these analyses require manual dashboard preparation and dependency on data analysts.

The objective of this project is to build an analytical assistant that reduces this dependency by allowing business users to directly ask questions and receive data-driven insights.


# 3. Solution Approach

The system follows an analytical assistant workflow:

User Business Question

        |
        ↓

Question Intent Detection

        |
        ↓

Relevant SQL Analytical Query

        |
        ↓

FMCG Database Analysis

        |
        ↓

Business Insight Generation

        |
        ↓

Recommendation


The assistant identifies the type of business question, performs the required aggregation on FMCG data using SQL queries, and converts analytical results into understandable business insights.


# 4. Technologies Used


Programming Language:
- Python


Libraries:
- Pandas
- SQLite3


Database:
- SQLite Database


Data Processing:
- CSV Dataset Processing


# 5. Dataset Description


Dataset Used:

extended_fmcg_demand_forecasting.csv


The dataset contains FMCG business information including:

- Date
- Product Category
- Sales Volume
- Price
- Promotion Status
- Store Location
- Region
- Weekday Information
- Supplier Cost
- Replenishment Lead Time
- Stock Level


The dataset is loaded into a SQLite database for analytical querying.


# 6. System Features Implemented


## 1. Promotion Effectiveness Analysis


Example Question:

Did promotion improve sales?


Functionality:

The system compares average sales during promotional and non-promotional periods.


Output Provides:

- Average sales without promotion
- Average sales with promotion
- Percentage sales improvement
- Business recommendation



## 2. Promotion Inventory Analysis


Example Question:

Which categories saw inventory reduction during promotions?


Functionality:

The system analyzes inventory levels during promotional periods and identifies categories requiring inventory monitoring.


Output Provides:

- Category with lower inventory availability
- Average stock level
- Inventory recommendation



## 3. Product Category Sales Analysis


Example Question:

Which product category has the highest sales?


Functionality:

The system calculates total sales volume by product category.


Output Provides:

- Best performing category
- Total sales volume
- Category ranking
- Business insight



## 4. Regional Sales Analysis


Example Question:

Which region has highest sales?


Functionality:

The system compares sales performance across different regions.


Output Provides:

- Highest performing region
- Total sales volume
- Regional comparison
- Business recommendation



## 5. Store Performance Analysis


Example Question:

Which store location performs best?


Functionality:

The system analyzes sales contribution by store location.


Output Provides:

- Best performing location
- Sales volume
- Store comparison insights



## 6. Inventory Risk Analysis


Example Question:

Which category has low inventory?


Functionality:

The system identifies categories with lower stock availability.


Output Provides:

- Category requiring attention
- Average inventory level
- Restocking recommendation



# 7. SQL Analytical Operations


The assistant performs analytical operations such as:

- SUM aggregation for sales analysis
- AVG calculation for sales and inventory analysis
- GROUP BY for category, region, and store comparison
- Filtering for promotional and inventory analysis


# 8. Project Execution


## Step 1: Install Required Libraries


Install dependencies:


pip install pandas



## Step 2: Keep Required Files Together


The project folder should contain:


FMCG_AI_Assistant/

|

|-- implementation.py

|

|-- extended_fmcg_demand_forecasting.csv

|

|-- README.md



## Step 3: Run Application


Execute:


python implementation.py



## Step 4: Ask Business Questions


Example:


Ask your business question:

Did promotion improve sales?


The assistant generates analytical insights.


# 9. Future Enhancements


The current prototype can be extended with:


- Integration with Large Language Models (LLMs)
- Dynamic natural language to SQL generation
- Retrieval Augmented Generation (RAG)
- Agent-based analytical workflows
- Interactive dashboards
- Real-time business data integration
- Support for complex multi-step queries


# 10. Limitations


Current limitations:


- The prototype supports predefined analytical intents.
- Complex unseen questions require additional query generation capabilities.
- The current version does not use an external LLM model.


Future LLM integration can improve flexibility and allow dynamic business query handling.


# 11. Conclusion


The FMCG AI Analytical Assistant demonstrates how conversational interfaces can simplify business analytics.

The system allows users to ask natural language business questions, performs SQL-based analysis on FMCG datasets, and provides structured insights with recommendations.

This prototype reduces dependency on manual analysis and demonstrates the foundation of an AI-powered business intelligence assistant.