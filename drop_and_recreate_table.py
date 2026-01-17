import os
import mysql.connector
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Read credentials
host = os.getenv("HOST")
user = os.getenv("USER")
password = os.getenv("PASS")
database = os.getenv("DATABASE")

print("Connecting to MySQL...")
conn_mysql = mysql.connector.connect(
    host=host,
    user=user,
    password=password,
    database=database,
)
cursor_mysql = conn_mysql.cursor()
print("✅ MySQL connection established!")

# Drop existing table
print("\n🗑️  Dropping old table...")
cursor_mysql.execute("DROP TABLE IF EXISTS amazon_data_2015_to_2025;")
conn_mysql.commit()
print("✅ Old table dropped!")

# Create new table with enhanced schema
print("\n📋 Creating new table with enhanced schema...")
cursor_mysql.execute(
    """
CREATE TABLE amazon_data_2015_to_2025 (
    TransactionID VARCHAR(50),
    OrderDate DATE,
    CustomerID VARCHAR(50),
    ProductID VARCHAR(50),
    ProductName VARCHAR(255),
    Category VARCHAR(100),
    SubCategory VARCHAR(100),
    Brand VARCHAR(100),
    OriginalPrice DECIMAL(15,2),
    DiscountedPrice DECIMAL(15,2),
    Quantity INT,
    FinalAmount DECIMAL(15,2),
    CustomerCity VARCHAR(100),
    CustomerState VARCHAR(100),
    CustomerTier VARCHAR(50),
    CustomerSpendingTier VARCHAR(50),
    CustomerAgeGroup VARCHAR(50),
    PaymentMethod VARCHAR(50),
    DeliveryDays INT,
    DeliveryType VARCHAR(50),
    IsPrimeMember TINYINT(1),
    IsFestivalSale TINYINT(1),
    FestivalName VARCHAR(100),
    CustomerRating DECIMAL(3,2),
    ReturnStatus VARCHAR(50),
    OrderMonth INT,
    OrderYear INT,
    OrderQuarter INT,
    ProductWeight DECIMAL(10,2),
    IsPrimeEligible TINYINT(1),
    ProductRating DECIMAL(3,2),
    CurrentStock INT,
    Supplier VARCHAR(100),
    SupplierDelay VARCHAR(20),
    CostINR DECIMAL(15,2),
    ProfitINR DECIMAL(15,2),
    ProfitMarginPercent DECIMAL(5,2),
    SentimentScore DECIMAL(5,2),
    ChurnRisk DECIMAL(5,2),
    TargetRevenue DECIMAL(15,2),
    TotalDemand INT,
    INDEX idx_year (OrderYear),
    INDEX idx_category (Category),
    INDEX idx_brand (Brand),
    INDEX idx_customer (CustomerID),
    INDEX idx_product (ProductID)
);
"""
)
conn_mysql.commit()
print("✅ New table created successfully with all columns!")

# Close connection
cursor_mysql.close()
conn_mysql.close()
print("\n✅ MySQL connection closed.")
print("\n" + "=" * 60)
print("🎉 Table recreation complete!")
print("=" * 60)
print("\n📝 Next steps:")
print("1. Run the data cleaning notebook: Notebook/data_cleaning.ipynb")
print("2. Load data to MySQL: py .\\db_connection\\db_connection.py")
print("3. Launch dashboard: streamlit run Dashboards\\dashboard.py")
