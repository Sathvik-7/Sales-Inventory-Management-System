"""
E-Commerce ETL Pipeline
Handles data extraction, transformation, and loading into SQL Server.
"""
import logging
from pathlib import Path
from typing import Dict, Any
import pandas as pd
import pyodbc

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ECommerceETL:
    """ETL Pipeline for extracting from CSVs, transforming, and loading into SQL Server."""

    def __init__(self, data_dir: str, connection_string: str) -> None:
        self.data_dir = Path(data_dir)
        self.connection_string = connection_string
        self.dataframes: Dict[str, pd.DataFrame] = {}

    def extract(self) -> None:
        """Extract all required CSV files into pandas DataFrames."""
        logger.info("Starting data extraction...")
        files = {
            'Customers': 'Customers.csv',
            'Suppliers': 'Suppliers.csv',
            'Products':  'Products.csv',
            'Orders':    'Orders.csv',
            'OrderDetails': 'OrderDetails.csv',
            'InventoryLog': 'InventoryLog.csv'
        }

        for table, filename in files.items():
            filepath = self.data_dir / filename
            try:
                self.dataframes[table] = pd.read_csv(filepath)
                logger.info(f"Successfully loaded {filename} ({len(self.dataframes[table])} rows).")
            except Exception as e:
                logger.error(f"Failed to read {filename} from {self.data_dir}: {e}")
                raise

        logger.info("Data extraction completed.")

    def transform(self) -> None:
        """Apply necessary data transformations and cleaning."""
        logger.info("Starting data transformation...")
        try:
            # Handle missing customer emails
            if 'Customers' in self.dataframes:
                df_cust = self.dataframes['Customers']
                df_cust['Email'] = df_cust['Email'].fillna('unknown@example.com')

            # Handle missing stock quantities
            if 'Products' in self.dataframes:
                df_prod = self.dataframes['Products']
                df_prod['StockQuantity'] = df_prod['StockQuantity'].fillna(0)

            # Handle missing total amounts
            if 'Orders' in self.dataframes:
                df_ord = self.dataframes['Orders']
                df_ord['TotalAmount'] = df_ord['TotalAmount'].fillna(0)

            logger.info("Data transformation completed.")
        except Exception as e:
            logger.error(f"Error during data transformation: {e}")
            raise

    def load(self) -> None:
        """Load the transformed data into the SQL Server database."""
        logger.info("Starting data loading to SQL Server...")
        try:
            with pyodbc.connect(self.connection_string) as conn:
                cursor = conn.cursor()
                
                # We load in a specific sequence to respect potential foreign key constraints
                load_order = [
                    'Customers', 'Suppliers', 'Products', 
                    'Orders', 'OrderDetails', 'InventoryLog'
                ]
                
                for table in load_order:
                    if table in self.dataframes:
                        self._load_table(table, self.dataframes[table], cursor)
                
                conn.commit()
                logger.info("Data loading completed successfully. All changes committed.")
        except Exception as e:
            logger.error(f"Database connection or execution error: {e}")
            raise

    def _load_table(self, table_name: str, df: pd.DataFrame, cursor: pyodbc.Cursor) -> None:
        """Helper method to load a single dataframe into a database table."""
        if df.empty:
            logger.warning(f"DataFrame for {table_name} is empty. Skipping.")
            return

        # Determine the primary key columns for duplicate checking
        # Assuming OrderDetails uses a composite key of the first two columns (OrderID, ProductID)
        pk_cols = [df.columns[0], df.columns[1]] if table_name == 'OrderDetails' else [df.columns[0]]
        
        inserted_count = 0
        skipped_count = 0

        for row in df.itertuples(index=False, name=None):
            row_dict = dict(zip(df.columns, row))
            
            # Construct a dynamic existence check using the identified primary keys
            where_clauses = [f"{col} = ?" for col in pk_cols]
            where_sql = " AND ".join(where_clauses)
            check_sql = f"SELECT COUNT(1) FROM {table_name} WHERE {where_sql}"
            pk_values = tuple([row_dict[col] for col in pk_cols])
            
            try:
                cursor.execute(check_sql, pk_values)
                exists = cursor.fetchone()[0] > 0
            except pyodbc.Error as e:
                logger.warning(f"Primary key check failed for {table_name}: {e}. Proceeding blind.")
                exists = False
            
            if exists:
                skipped_count += 1
                continue

            # Insert the row if it does not already exist
            placeholders = ','.join(['?'] * len(df.columns))
            insert_sql = f"INSERT INTO {table_name} VALUES ({placeholders})"
            
            try:
                cursor.execute(insert_sql, row)
                inserted_count += 1
            except pyodbc.IntegrityError:
                # Silently catch database-level duplicates
                skipped_count += 1
            except pyodbc.Error as e:
                logger.error(f"Error inserting row into {table_name}: {e}")

        if inserted_count == 0 and skipped_count > 0:
            logger.info(f"Data is already available in {table_name} table. Skipped {skipped_count} existing records.")
        else:
            logger.info(f"Table {table_name}: Inserted {inserted_count} new rows, Skipped {skipped_count} existing rows.")

    def run(self) -> None:
        """Execute the full ETL pipeline."""
        logger.info("--- Initiating E-Commerce ETL Pipeline ---")
        try:
            self.extract()
            self.transform()
            self.load()
            logger.info("--- ETL Pipeline Finished Successfully ---")
        except Exception as e:
            logger.critical(f"ETL Pipeline Failed: {e}")
            raise

if __name__ == "__main__":
    # Configuration parameters
    DATA_DIRECTORY = 'data'
    DB_CONNECTION_STRING = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=server_name;"
        "DATABASE=database_name;"
        "Trusted_Connection=yes;"
    )

    # Instantiate and run the pipeline
    etl_pipeline = ECommerceETL(
        data_dir=DATA_DIRECTORY,
        connection_string=DB_CONNECTION_STRING
    )
    
    etl_pipeline.run()