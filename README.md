🌍 Global Superstore – Retail Returns Analytics & Prediction System

An End-to-End Business Intelligence and Predictive Analytics project focused on analyzing retail product returns, identifying business performance issues, and predicting return-prone orders.

📌 Project Overview

Product returns are a major challenge in the retail and e-commerce industry, leading to revenue losses, additional shipping costs, and reduced profitability.

This project aims to transform raw retail transaction data into actionable business insights through an integrated BI and Machine Learning solution.

Our solution combines ETL processes, data warehousing, interactive dashboards, and predictive modeling to help businesses understand return patterns and make data-driven decisions.

🎯 Business Objectives

- Analyze product return patterns across different categories and regions.
- Measure the financial impact of returned orders on sales and profitability.
- Identify products and shipping methods associated with higher return rates.
- Understand the relationship between discounts and profit margins.
- Predict orders that are more likely to be returned using Machine Learning.
- Provide actionable recommendations to improve business performance.

🛠️ Technologies & Tools

Technology| Purpose
SQL Server| Database Management
SSIS| ETL & Data Integration
Power BI| Interactive Dashboards
DAX| Measures & Business Calculations
Python| Machine Learning
Pandas| Data Manipulation
Scikit-learn| Predictive Modeling

🔄 Project Workflow

1. Data Extraction & Transformation (ETL)

- Extracted Orders and Returns datasets.
- Handled duplicate records and missing values.
- Integrated datasets using Merge Join.
- Created a binary return indicator ("IsReturned").
- Loaded the processed data into SQL Server using SSIS.

2. Data Warehouse Design

Designed a Star Schema in SQL Server consisting of:

- Fact_Orders: Central fact table containing transaction-level data.
- Dim_Customer: Customer-related information.
- Dim_Product: Product categories and subcategories.
- Dim_Date: Calendar table for time-based analysis.

3. Business Intelligence & Visualization

Developed a multi-page interactive Power BI dashboard:

Page 1 – Executive Overview

- Total Sales and Profit.
- Total Orders and Returned Orders.
- Annual return trends.
- Geographic and customer segment analysis.

Page 2 – Products & Categories

- Returns by product subcategory.
- Returned sales by category.
- Product-level return analysis.

Page 3 – Shipping & Regions

- Returns by shipping mode.
- Regional return patterns.
- Shipping costs associated with returned orders.

Page 4 – Returns & Profitability

- Return rates by subcategory.
- Returned Sales and Net Sales.
- Monthly return trends.
- Profit margin analysis by discount range.

4. Machine Learning – Decision Tree Classifier

Implemented a Decision Tree Classification model using Python and Scikit-learn to predict whether an order is likely to be returned.

Key Steps:

- Aggregated transaction records at the Order ID level.
- Performed feature engineering.
- Handled missing values using imputation.
- Applied One-Hot Encoding to categorical features.
- Used stratified Train/Test splitting.
- Evaluated the model using Accuracy, Precision, Recall, F1-Score, and Confusion Matrix.

Selected Model Configuration:

- Algorithm: Decision Tree Classifier.
- Max Depth: 5.
- Minimum Samples Leaf: 20.
- Class Weights: "{0: 1, 1: 5}".

Model Performance:

- Accuracy: 90.63%.
- Returned Orders Precision: 16%.
- Returned Orders Recall: 23%.
- Returned Orders F1-Score: 19%.

Note: Accuracy alone is not sufficient to evaluate this model because returned orders represent a minority class.

📊 Key Business Insights

The analysis revealed several important findings:

- Overall return rate was approximately 4.68%.
- Returned sales accounted for approximately $819K.
- Returned shipping costs reached approximately $89K.
- Discounts exceeding 20% were associated with significantly negative profit margins.
- Tables, Fasteners, and Appliances showed some of the highest return rates.

Business Recommendations

1. Improve discount governance for heavily discounted products.
2. Conduct quality and packaging audits for high-return subcategories.
3. Review shipping performance in regions with high return volumes.
4. Use predictive risk flags to identify orders that may require additional verification.

👥 Team Members

Member| Name| Contribution
1| Yusuf Essam| Team Member
2| Adel Yasser| Team Member
3| Abdullah| Team Member
4| Yusuf Ahmed| Team Member
5| Taha| DAX Measures & Calculations
6| Adel Yasser| Machine Learning Implementation

📁 Project Deliverables

- SSIS ETL Package.
- SQL Server Database Scripts and Backup.
- Power BI Dashboard (".pbix").
- Python Machine Learning Script ("ML.py").
- Final Project Documentation (".pdf").

🏆 Academic Recognition

This project received bonus marks for its creative and meaningful business problem, demonstrating how Business Intelligence and Machine Learning can be integrated to address a real-world business challenge.

🎓 Academic Context

Developed as a Final Project for the Business Intelligence & Data Analytics course.

Helwan University – Faculty of Computers and Artificial Intelligence

---

⭐ If you find this project interesting, feel free to explore the repository!
