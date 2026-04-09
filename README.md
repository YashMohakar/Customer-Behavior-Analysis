# Customer-Behavior-Analysis
Data analysis project showcasing customer behavior analysis using python, sql and power Bi .


# 📊 Customer Shopping Behavior Analysis  

## 🔍 Project Overview  
This project analyzes customer shopping behavior using transactional data to uncover insights into spending patterns, customer segmentation, and product preferences. The goal is to generate actionable business insights for better decision-making.

---

## 📁 Dataset Information  
- Total Records: **3,900+ transactions**  
- Features: **18 columns**  
- Includes:  
  - Customer demographics (Age, Gender, Location)  
  - Purchase details (Item, Category, Amount)  
  - Behavioral data (Discount, Subscription, Frequency, Ratings)  

---

## ⚙️ Tools & Technologies  
- Python (Pandas) → Data Cleaning & Preprocessing  
- SQL (SQLite/PostgreSQL) → Data Analysis  
- Power BI → Dashboard & Visualization  

---

## 🧹 Data Cleaning & Preparation  
- Handled missing values in Review Rating using median  
- Renamed columns for consistency  
- Created new features:  
  - age_group  
  - purchase_frequency_days  
- Removed redundant columns  

---

## 📊 Key Analysis Performed  
- Revenue analysis by gender and age group  
- Top-rated and most purchased products  
- Impact of discounts and shipping type  
- Customer segmentation: New, Returning, Loyal  
- Subscription behavior analysis  

---

## 📈 Dashboard  
An interactive Power BI dashboard was created to visualize:  
- Revenue trends  
- Customer segmentation  
- Product performance  
- Subscription distribution  

---

## 💡 Key Insights  
- Male customers contributed higher revenue than female customers  
- Young adults generated the highest revenue  
- Non-subscribers contributed majority of total revenue  
- Loyal customers form the largest segment  

---

## 📂 Project Structure  
Customer-Behavior-Analysis/
│
├── data/
│   ├── customer_raw_data.csv
│   └── customer_cleaned_data.csv
│
├── scripts/
│   ├── data_cleaning.py
│   └── sql_analysis.py
│
├── dashboard/
│   └── customer_behavior_dashboard.pbix
│
├── report/
│   └── customer_behavior_analysis_report.pdf
│
├── README.md
└── LICENSE

---

## 🚀 How to Run  
1. Run data_cleaning.py to clean dataset  
2. Load cleaned data into SQL database  
3. Run sql_analysis.py for analysis  
4. Open .pbix file in Power BI to view dashboard  

---

## 🎯 Business Recommendations  
- Improve subscription conversion strategy  
- Implement loyalty programs  
- Optimize discount policies  
- Target high-value customer segments  

---

## 👤 Author  
**Yash Mohakar**  
GitHub:https://github.com/YashMohakar

---

## 📜 License  
This project is licensed under the MIT License
