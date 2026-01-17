# 🚀 Quick Start - Amazon India Sales Analytics Dashboard

## ⚡ Fast Setup (5 Steps)

### Step 1: Install MySQL (if not installed)
1. Download: https://dev.mysql.com/downloads/installer/
2. Install "Developer Default"
3. Set root password during setup
4. Create database and user:
```sql
CREATE DATABASE amazon_analytics;
CREATE USER 'amazon_user'@'localhost' IDENTIFIED BY 'YourPassword123';
GRANT ALL PRIVILEGES ON amazon_analytics.* TO 'amazon_user'@'localhost';
FLUSH PRIVILEGES;
```

### Step 2: Setup Python Environment
```cmd
cd d:\GUVI\amazon-india-2015-to-2025-sales-analytics-dashboard
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Configure Environment
Copy `.env.example` to `.env` and update:
```env
HOST=localhost
USER=amazon_user
PASS=YourPassword123
DATABASE=amazon_analytics
```

### Step 4: Run Data Pipeline
```cmd
# 1. Open VS Code
# 2. Open: Notebook/data_cleaning.ipynb
# 3. Update dataset_folder path (around line 430)
# 4. Run All Cells (Ctrl+Shift+Enter)
# 5. Wait for completion (~5-10 minutes)
```

Then load to MySQL:
```cmd
.\.venv\Scripts\activate
py .\db_connection\db_connection.py
```

### Step 5: Launch Dashboard
```cmd
.\.venv\Scripts\activate
streamlit run Dashboards\dashboard.py
```

Open browser: **http://localhost:8501**

---

## 📊 What You Get

### 4 Interactive Dashboard Pages:
1. **Executive & Financial Overview**
   - Total Revenue, AOV, Transactions, Active Customers
   - Sales by Year, Category Revenue, Profit Margins, Target vs Actual

2. **Product, Brand & Inventory**
   - Top Products, Market Share, Product Ratings
   - Order Status, Sentiment Score, Demand vs Stock

3. **Operations & Predictive Insights**
   - On-Time Delivery, Avg Delivery Days, Return Rate, Churn Risk
   - Payment Methods, Festival Orders, Supplier Performance

4. **Customer Analytics**
   - Customer Tiers, Prime vs Non-Prime
   - Top Cities, Customer Ratings

---

## 🆕 Enhanced Features Added

### New Data Columns (10):
- **current_stock**: Inventory levels
- **supplier**: Supplier mapping
- **supplier_delay**: Performance indicator
- **cost_inr**: Product costs
- **profit_inr**: Transaction profits
- **profit_margin_percent**: Profit margins
- **sentiment_score**: Customer sentiment
- **churn_risk**: Churn prediction
- **target_revenue**: Revenue targets
- **total_demand**: Product demand

### Dashboard Improvements:
- ✅ 30+ Interactive Plotly visualizations
- ✅ 4-page navigation with sidebar
- ✅ Dynamic filtering (Year, Category)
- ✅ Professional styling matching Power BI
- ✅ Real-time MySQL connectivity
- ✅ Responsive layout

---

## 🔧 Troubleshooting

**MySQL Connection Error?**
```cmd
sc query MySQL80
mysql --version
# Check .env credentials
```

**File Not Found?**
```cmd
# Run data_cleaning.ipynb first
# Check paths in .env file
```

**Import Errors?**
```cmd
.\.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 📚 Documentation

- **SETUP_GUIDE.md**: Detailed setup instructions
- **ENHANCEMENT_SUMMARY.md**: Complete list of changes
- **README.md**: Project overview

---

## 🎯 Project Status

✅ Data Cleaning (10 challenges)  
✅ EDA Visualizations (20+ plots)  
✅ SQL Integration (Optimized schema)  
✅ Dashboard (30+ visualizations)  
✅ Enhanced Features (10 new columns)  
✅ Documentation (Complete)  

**Ready for Deployment!** 🎉

---

**Need Help?** Check SETUP_GUIDE.md for detailed instructions.
