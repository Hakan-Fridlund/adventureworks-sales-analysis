# AdventureWorks Sales Analysis

SQL Server sales analysis using **AdventureWorks2025**, Python and Jupyter Notebook.

The project explores sales data from the AdventureWorks database to identify sales patterns across product categories, months and regions. SQL is used for data retrieval, joins and aggregations, while Python is used to retrieve, validate and visualize the results.

## Project objectives

The analysis addresses three main business questions:

1. **Sales by product category:** Which product categories generate the highest and lowest sales amounts?
2. **Monthly sales trends:** How does the sales amount change over the available period?
3. **Sales by region:** How does sales performance vary between regions, and does the region with the highest sales also have the most customers?

The project also includes a reusable reporting function for comparing sales between two user-defined periods.

## Data source

The project uses the **AdventureWorks2025** sample database provided by Microsoft.

Relevant tables include:

- `Sales.SalesOrderDetail`
- `Sales.SalesOrderHeader`
- `Production.Product`
- `Production.ProductSubcategory`
- `Production.ProductCategory`
- `Sales.SalesTerritory`

Sales amounts are calculated using LineTotal from Sales.SalesOrderDetail. This represents order line amounts, including quantity and discounts, but excluding tax and freight.

All registered order amounts are included regardless of order status. They should therefore not be interpreted as verified paid revenue.

## Tech stack

- **SQL Server 2025** – Database management and SQL queries
- **Python** – Data retrieval and analysis workflow
- **Pandas** – DataFrames and result validation
- **Matplotlib, Seaborn** – Data visualization
- **Jupyter Notebook** – Analysis, documentation and reporting
- **Git & GitHub** – Version control and project management

## Setup and execution

### 1. Restore the database

Download AdventureWorks2025.bak from the course materials and restore it in SQL Server 2025 using the database name AdventureWorks2025.

The database backup is not included in this repository.

### 2. Install dependencies

Install the Python packages: pip install -r requirements.txt. Microsoft ODBC Driver 18 for SQL Server must also be installed separately.

### 3. Configure the database connection

Edit the settings cell at the top of the notebook (server, port, auth, username). For SQL login, set auth = "sql"; the password is requested when the cell runs. trust_local_certificate = True is intended only for a local server with a self-signed certificate. The helper file viz.py must be in the same folder as the notebook.

### 4. Run the notebook

Open `sales_analysis.ipynb` notebook directly in VS Code.

Make sure the local SQL Server database is running and the connection settings are correct before executing the notebook.

Run all cells from beginning to end to reproduce the analysis.

## Deliverables

- A Jupyter Notebook containing SQL queries, retrieved results, validation, visualizations and explanations.
- A short recorded presentation demonstrating one of the three analyses.
