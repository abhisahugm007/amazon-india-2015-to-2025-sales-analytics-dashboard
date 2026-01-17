# Amazon India Sales Analytics Dashboard - Setup Guide

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.10+**
- **MySQL Server 8.0+** (Community Edition)
- **Git** (for version control)
- **VS Code** (recommended)

---

## 📋 Step-by-Step Setup

### 1. Install MySQL Server

#### Download & Install
1. Download MySQL Installer from: https://dev.mysql.com/downloads/installer/
2. Choose "MySQL Installer for Windows (Community)"
3. Run the installer and select "Developer Default"
4. During configuration:
   - Config Type: **Development Computer**
   - Port: **3306**
   - Authentication: **Strong Password Encryption**
   - Set **root password** (remember this!)
   - Create a user: `amazon_user` with password

#### Verify Installation
```cmd
mysql --version
sc query MySQL80
```

#### Create Database
Open MySQL Workbench or MySQL Shell and run:
```sql
CREATE DATABASE amazon_analytics;
CREATE USER 'amazon_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON amazon_analytics.* TO 'amazon_user'@'localhost';
FLUSH PRIVILEGES;
```

---

### 2. Setup Python Environment

#### Navigate to Project Directory
```cmd
cd d:\GUVI\amazon-india-2015-to-2025-sales-analytics-dashboard
```

#### Create Virtual Environment
```cmd
py -m venv .venv
```

#### Activate Virtual Environment
```cmd
.\.venv\Scripts\activate
```

#### Install Dependencies
```cmd
pip install -r requirements.txt
```

---

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
# Database Configuration
HOST=localhost
USER=amazon_user
PASS=your_password
DATABASE=amazon_analytics

# Optional: Dataset Path
DATASET_FOLDER=D:\GUVI\amazon-india-2015-to-2025-sales-analytics-dashboard\amazon_data
```

**Important**: Replace `your_password` with your actual MySQL password!

---

### 4. Generate Cleaned Data

#### Open the Data Cleaning Notebook
1. Open VS Code
2. Navigate to: `Notebook/data_cleaning.ipynb`
3. Make sure Python environment is activated
4. Update `dataset_folder` path if needed (line ~430)

#### Run All Cells
1. Select "Run All" from the notebook toolbar
2. Wait for data cleaning to complete (~5-10 minutes)
3. Verify output: `amazon_data/amazon_india_cleaned_data.csv` is created

#### Expected Output
```
Amazon Complete loaded: (999999, 45)
Amazon Products loaded: (2000, 12)
Data Cleaning Completed!
Adding stock/inventory data...
Adding supplier data...
Calculating profit margins...
Adding sentiment scores...
Calculating churn risk...
Adding target revenue...
Calculating inventory metrics...
Enhanced features added successfully!
Final dataset shape: (999999, 56)
```

---

### 5. Load Data into MySQL

#### Run Database Connection Script
```cmd
.\.venv\Scripts\activate
py .\db_connection\db_connection.py
```

#### Expected Output
```
MySQL connection established!
Dashboard table created successfully!
Inserting batches: 100%|████████████████| 200/200 [05:30<00:00,  1.65s/it]
All data inserted successfully into the dashboard table!
MySQL connection closed.
```

**Note**: This may take 5-10 minutes depending on your system.

---

### 6. Run Streamlit Dashboard

#### Start the Dashboard
```cmd
.\.venv\Scripts\activate
streamlit run Dashboards\dashboard.py
```

#### Access the Dashboard
- Local URL: http://localhost:8501
- Network URL: http://192.168.x.x:8501 (for other devices on your network)

---

## 📊 Dashboard Features

### Page 1: Executive & Financial Overview
- **KPIs**: Total Revenue, Avg Order Value, Transactions, Active Customers
- **Visualizations**:
  - Sales by Year (Bar Chart)
  - Category-wise Revenue (Bar Chart)
  - Profit Margin by Category (Bar Chart)
  - Total vs Target Revenue (Grouped Bar Chart)
  - Cost vs Revenue Comparison (Combo Chart)

### Page 2: Product, Brand & Inventory
- **Visualizations**:
  - Top Products by Revenue (Horizontal Bar)
  - Brand-wise Market Share (Pie Chart)
  - Product Ratings Distribution (Bar Chart)
  - Order Status Overview (Bar Chart)
  - Review Sentiment Score (Gauge)
  - Product Profit Margin % (Bar Chart)
  - Demand vs Stock Analysis (Grouped Bar)

### Page 3: Operations & Predictive Insights
- **KPIs**: On-Time Delivery %, Avg Delivery Days, Return Rate %, Avg Churn Risk
- **Visualizations**:
  - Payment Method Distribution (Pie Chart)
  - Churn Prediction (Gauge)
  - Average Delivery Days by Tier (Bar Chart)
  - Festival Orders (Pie Chart)
  - Supplier Performance Overview (Data Table)
  - Seasonal Planning (Area Chart)

### Page 4: Customer Analytics
- **Visualizations**:
  - Customer Tier Distribution (Bar Chart)
  - Prime vs Non-Prime Revenue (Pie Chart)
  - Top Cities by Revenue (Horizontal Bar)
  - Customer Rating Distribution (Bar Chart)

---

## 🔧 Troubleshooting

### Issue: MySQL Connection Error
**Solution**:
1. Verify MySQL service is running: `sc query MySQL80`
2. Check credentials in `.env` file
3. Test connection in MySQL Workbench

### Issue: File Not Found Error
**Solution**:
1. Ensure you ran the data cleaning notebook first
2. Check the path in `.env` or `db_connection.py`
3. Verify `amazon_india_cleaned_data.csv` exists

### Issue: Missing Python Packages
**Solution**:
```cmd
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue: Streamlit Import Error
**Solution**:
```cmd
.\.venv\Scripts\activate
pip install streamlit plotly
```

---

## 📝 Data Quality Enhancements

The following features have been added to meet project requirements:

### New Columns Added:
1. **current_stock** - Product inventory levels (50-500 units)
2. **supplier** - Supplier/manufacturer mapping
3. **supplier_delay** - Delivery performance indicator (On Time/Delay)
4. **cost_inr** - Product cost (70% of discounted price)
5. **profit_inr** - Profit per transaction
6. **profit_margin_percent** - Profit margin percentage
7. **sentiment_score** - Customer sentiment (0-100 scale)
8. **churn_risk** - Customer churn risk score (0-15 scale)
9. **target_revenue** - Target revenue (105% of actual)
10. **total_demand** - Total product demand

### Database Optimizations:
- Proper data types (INT, DECIMAL, TINYINT for booleans)
- Indexes on: OrderYear, Category, Brand, CustomerID, ProductID
- Foreign key relationships (ready for normalization)

---

## 📚 Project Structure

```
amazon-india-2015-to-2025-sales-analytics-dashboard/
│
├── amazon_data/                          # Raw and cleaned datasets
│   ├── amazon_india_complete_2015_2025.csv
│   ├── amazon_india_products_catalog.csv
│   └── amazon_india_cleaned_data.csv     # Generated after cleaning
│
├── Notebook/                             # Jupyter notebooks
│   ├── data_cleaning.ipynb               # Data cleaning pipeline
│   └── amazon_EDA.ipynb                  # Exploratory Data Analysis
│
├── db_connection/                        # Database integration
│   └── db_connection.py                  # MySQL loader script
│
├── Dashboards/                           # Streamlit dashboard
│   └── dashboard.py                      # Main dashboard application
│
├── requirements.txt                      # Python dependencies
├── .env                                  # Environment variables (create this)
├── README.md                             # Project documentation
└── SETUP_GUIDE.md                        # This file
```

---

## 🎯 Project Deliverables Checklist

- [x] **Data Cleaning Pipeline** - 10 cleaning challenges completed
- [x] **EDA Visualizations** - 20 comprehensive plots
- [x] **SQL Database Integration** - MySQL with optimized schema
- [x] **Interactive Dashboard** - Streamlit with 30+ visualizations
- [x] **Business Insights** - Executive, Product, Operations, Customer analytics
- [x] **Enhanced Features** - Stock, Supplier, Profit, Sentiment, Churn, Target
- [x] **Documentation** - Complete setup guide and README

---

## 📈 Next Steps

### For Power BI Integration:
1. Install Power BI Desktop
2. Connect to MySQL: Get Data → MySQL database
3. Server: localhost, Database: amazon_analytics
4. Import table: amazon_data_2015_to_2025
5. Create visualizations similar to Streamlit dashboard

### For Further Development:
1. **Normalized Schema**: Create separate tables for customers, products, transactions
2. **Real-time Updates**: Add data refresh functionality
3. **Forecasting Models**: Implement time series forecasting
4. **API Integration**: Build REST API for external access
5. **Authentication**: Add user login and role-based access

---

## 📞 Support

For issues or questions:
- Check the Troubleshooting section above
- Review project documentation in README.md
- Refer to course materials and reference links

---

## 🎓 Learning Outcomes

After completing this project, you will have hands-on experience with:
- Advanced Python data cleaning and transformation
- Large dataset handling (~1M records)
- SQL database design and optimization
- Interactive dashboard development
- Business intelligence and data storytelling
- End-to-end data pipeline creation

---

**Last Updated**: January 17, 2026
**Version**: 2.0 - Enhanced with all dashboard features
