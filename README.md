# E-Commerce Sales and Inventory Management System

An end-to-end Data Engineering and Database Management project that demonstrates a robust ETL (Extract, Transform, Load) pipeline, relational database design, automated business logic via stored procedures, and advanced SQL analytics. 

This system is designed to simulate a real-world e-commerce environment, managing customers, suppliers, products, active orders, and inventory tracking.

## 🚀 Features

* **Automated Python ETL Pipeline**: A professional-grade, object-oriented Python script (`ETL.py`) that extracts raw CSV data, cleans missing values using `pandas`, and loads it idempotently into a SQL Server database via `pyodbc`.
* **Relational Database Design**: A fully normalized SQL Server database schema (`ECommerceDB`) ensuring referential integrity across 6 core tables.
* **Stored Procedures**: Encapsulated business logic for complex transactions, such as securely adding new orders (`AddNewOrder.sql`) and automatically updating stock and inventory logs.
* **Business Intelligence & Analytics**: A comprehensive suite of advanced SQL queries (`Staging.sql`) to generate actionable business insights, including:
  * Customer Lifetime Value (CLV)
  * Monthly and Daily Sales Trends
  * automated Low Stock / Restock Alerts
  * Top-performing Products and High-Value Customers

## 🛠️ Technology Stack

* **Database**: Microsoft SQL Server, T-SQL
* **Language**: Python 3.x
* **Libraries**: `pandas` (Data manipulation), `pyodbc` (Database connectivity), `logging` (Execution tracking)

## 📁 Project Structure

```text
├── data/
│   ├── Customers.csv          # Raw customer data
│   ├── InventoryLog.csv       # Historical inventory changes
│   ├── OrderDetails.csv       # Line-item order data
│   ├── Orders.csv             # High-level order records
│   ├── Products.csv           # Product catalog and stock
│   └── Suppliers.csv          # Supplier contact data
├── SQL/
│   ├── CreateTables.sql       # DDL script to initialize the database schema
│   ├── Staging.sql            # Analytical queries and business intelligence
│   └── StoredProcedures/
│       ├── AddNewOrder.sql    # SP to process orders and adjust inventory
│       └── UpdateInventory.sql# SP to handle manual inventory restocks
├── ETL.py                     # Main Python ETL Pipeline script
└── README.md                  # Project documentation
```

## ⚙️ Setup and Installation

### 1. Database Setup
1. Open SQL Server Management Studio (SSMS) or Azure Data Studio.
2. Execute the `SQL/CreateTables.sql` script to create the `ECommerceDB` database and its relational tables.
3. Import the Stored Procedures by executing the scripts located in the `SQL/StoredProcedures/` directory.

### 2. Python Environment Setup
Ensure you have Python 3.8+ installed. Install the required dependencies:

```bash
pip install pandas pyodbc
```

### 3. Configuration
Update the database connection string inside `ETL.py` to match your local or remote SQL Server credentials:

```python
DB_CONNECTION_STRING = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=your_server_name;"
    "DATABASE=ECommerceDB;"
    "Trusted_Connection=yes;"
)
```

## 📊 Usage

### Running the ETL Pipeline
To extract data from the `data/` folder, transform it, and load it into your SQL Server database, simply execute the pipeline:

```bash
python ETL.py
```
*Note: The pipeline is designed to be idempotent. It safely checks for existing records to prevent data duplication if run multiple times.*

### Generating Insights
Run the queries within `SQL/Staging.sql` against your database to view business analytics, such as the highest generating revenue products or urgent stock alerts. 

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.
