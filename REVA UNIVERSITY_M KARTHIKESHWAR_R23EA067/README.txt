FMCG AI Analytical Assistant
OneTapp Consulting - AI Engineer Assessment Round 1

1. Project Overview
-------------------
This project implements an AI-assisted analytical interface for an FMCG organization.

The system helps business users obtain insights about:
- Product sales performance
- Promotion effectiveness
- Inventory levels
- Regional/store sales comparison
- Campaign impact analysis
Instead of depending on manual dashboard analysis, users can ask business questions in natural language and receive analytical responses.

2. Problem Statement
--------------------
Business teams frequently require answers related to:
- Promotional campaign performance
- Sales trends
- Inventory movement
- Product category performance
The proposed AI assistant reduces dependency on analysts by allowing conversational access to business insights.

3. Solution Approach
--------------------
The solution follows the flow:
User Question
      |
      ↓
Question Intent Detection
      |
      ↓
SQL Query Generation
      |
      ↓
Database Analysis
      |
      ↓
Business Insight Response

4. Technologies Used
--------------------

Programming Language:
- Python

Libraries:
- Pandas
- SQLite3

Database:
- SQLite

Data Processing:
- CSV Dataset

5. Dataset
----------
Dataset:
extended_fmcg_demand_forecasting.csv

Dataset contains:
- Date
- Product Category
- Sales Volume
- Price
- Promotion
- Store Location
- Weekday
- Supplier Cost
- Replenishment Lead Time
- Stock Level

6. Features Implemented
-----------------------
1. Product Sales Analysis

Example:
"Which product category has highest sales?"
Output:
Returns the best performing product category based on total sales volume.
2. Promotion Effectiveness Analysis
Example:
"Did promotions improve sales?"
Output:
Compares average sales with and without promotions.

3. Inventory Analysis
Example:
"Which category has low inventory?"
Output:
Identifies categories requiring inventory monitoring.
4. Location Performance Analysis
Example:
"Which location has highest sales?"
Output:
Returns the highest performing store location.
5. Campaign Impact Analysis
Example:
"Did promotion improve sales in Urban location?"
Output:
Analyzes promotion impact for a specific location.

7. How to Run
------------
Step 1:
Install required libraries:
pip install pandas

Step 2:
Keep these files in the same folder:
- implementation.py
- extended_fmcg_demand_forecasting.csv

Step 3:
Run:
python implementation.py

Step 4:
Enter business questions when prompted.

8. Future Improvements
---------------------
Possible enhancements:
- Integrate Large Language Models (LLMs)
- Implement Retrieval Augmented Generation (RAG)
- Add automatic SQL generation
- Add dashboard visualization
- Support more complex business queries

9. Conclusion
-------------
The prototype demonstrates an AI-powered analytical assistant capable of converting natural language business questions into structured analytical operations and providing meaningful business insights.