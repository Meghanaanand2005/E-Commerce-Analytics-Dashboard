# Customer Segmentation Analysis

## 📊 RFM Analysis | K-Means Clustering | PCA | Interactive Streamlit Dashboard

An end-to-end **Customer Segmentation and Analytics project** that analyzes e-commerce purchasing behavior, identifies meaningful customer groups using **RFM analysis and K-Means clustering**, visualizes customer segments using **PCA**, and provides actionable business recommendations through an interactive **Streamlit dashboard**.

The project transforms transaction-level data into customer-level insights that can help businesses improve customer retention, engagement, targeting, and revenue.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Business Problem](#-business-problem)
- [Project Objectives](#-project-objectives)
- [Dataset](#-dataset)
- [Data Columns](#-data-columns)
- [Data Cleaning and Preprocessing](#-data-cleaning-and-preprocessing)
- [Exploratory Data Analysis](#-exploratory-data-analysis)
- [Customer-Level Analysis](#-customer-level-analysis)
- [RFM Analysis](#-rfm-analysis)
- [RFM Workflow](#-rfm-workflow)
- [Machine Learning](#-machine-learning)
- [K-Means Clustering](#-k-means-clustering)
- [Selecting the Number of Clusters](#-selecting-the-number-of-clusters)
- [Final Customer Segments](#-final-customer-segments)
- [Customer Cluster Analysis](#-customer-cluster-analysis)
- [PCA Analysis](#-pca-analysis)
- [Key Business Insights](#-key-business-insights)
- [Business Recommendations](#-business-recommendations)
- [Strategy Framework](#-strategy-framework)
- [Interactive Dashboard](#-interactive-dashboard)
- [Dashboard Features](#-dashboard-features)
- [Technology Stack](#-technology-stack)
- [Project Workflow](#-project-workflow)
- [Project Structure](#-project-structure)
- [How to Run](#-how-to-run)
- [Results](#-results)
- [Future Enhancements](#-future-enhancements)
- [Conclusion](#-conclusion)

---

# 📌 Project Overview

Customer segmentation is the process of dividing customers into meaningful groups based on their purchasing behavior.

This project uses transaction-level e-commerce data to create a complete customer analytics pipeline.

The analysis combines:

- Data cleaning
- Exploratory Data Analysis
- Customer-level aggregation
- RFM analysis
- Feature engineering
- Feature scaling
- K-Means clustering
- Cluster evaluation
- PCA visualization
- Business segmentation
- Strategic recommendations
- Interactive Streamlit dashboard

The final solution converts raw transaction data into actionable customer intelligence.

---

# 💼 Business Problem

Businesses often have thousands of transactions but limited visibility into **which customers are most valuable, which customers are becoming inactive, and how different customer groups should be approached**.

A single marketing strategy for every customer can result in:

- Poor customer retention
- Inefficient marketing spending
- Missed high-value customers
- Low customer engagement
- Reduced revenue opportunities

This project addresses the problem by identifying customer segments based on purchasing behavior and translating those segments into targeted business strategies.

---

# 🎯 Project Objectives

The major objectives are:

1. Clean and preprocess the e-commerce transaction dataset.
2. Perform exploratory data analysis.
3. Analyze customer purchasing behavior.
4. Calculate customer-level RFM metrics.
5. Segment customers using RFM analysis.
6. Apply K-Means clustering for machine-learning-based segmentation.
7. Evaluate different cluster sizes using inertia and silhouette score.
8. Select the most suitable number of customer clusters.
9. Visualize customer segments using PCA.
10. Generate business insights from the identified segments.
11. Recommend targeted strategies for each customer group.
12. Build an interactive Streamlit dashboard for business users.

---

# 📂 Dataset

The project uses an e-commerce transaction dataset containing customer purchases.

### Dataset size

- **Transactions:** 3,660
- **Customers:** 1,454
- **Columns:** 8 original columns
- **Duplicate rows:** 0

The dataset contains information related to customers, products, categories, prices, discounts, payment methods, and purchase dates.

---

# 📋 Data Columns

The original dataset contains the following columns:

| Column | Description |
|---|---|
| `User_ID` | Unique customer identifier |
| `Product_ID` | Unique product identifier |
| `Category` | Product category |
| `Price (Rs.)` | Original product price |
| `Discount (%)` | Discount percentage |
| `Final_Price(Rs.)` | Price paid after discount |
| `Payment_Method` | Payment method used |
| `Purchase_Date` | Date of purchase |

Additional analytical columns were created during preprocessing and feature engineering.

These include:

- Year
- Month
- Month Name
- Day
- Day Name
- Quarter
- Year-Month
- Discount Amount
- Calculated Discount %
- Revenue

---

# 🧹 Data Cleaning and Preprocessing

The dataset was inspected for:

- Missing values
- Duplicate records
- Incorrect data types
- Invalid dates
- Numerical inconsistencies
- Feature quality

### Preprocessing activities included:

- Loading the raw dataset using Pandas.
- Inspecting dataset dimensions and data types.
- Checking missing values.
- Checking duplicate rows.
- Converting `Purchase_Date` into datetime format.
- Creating date-related features.
- Calculating discount amounts.
- Creating revenue-related variables.
- Preparing customer-level data for analysis.
- Saving the cleaned dataset into the processed data directory.

The processed dataset was saved for reuse in the analytics workflow.

---

# 📈 Exploratory Data Analysis

Exploratory Data Analysis was performed to understand overall purchasing behavior.

The analysis explored:

- Revenue distribution
- Product categories
- Customer purchasing patterns
- Discount behavior
- Payment methods
- Purchase timing
- Transaction values
- Customer contribution to revenue

EDA helped identify patterns that were later used for customer segmentation.

---

# 👥 Customer-Level Analysis

Transaction-level records were aggregated to the customer level.

For each customer, the following metrics were calculated:

- Recency
- Frequency
- Monetary value
- Average transaction value
- Total discount
- Number of categories purchased
- Number of products purchased

This transformation converted individual transactions into customer-level behavioral profiles.

---

# 📊 RFM Analysis

RFM analysis was used to understand customer behavior through three dimensions.

### Recency

Measures how recently a customer made a purchase.

Lower recency indicates more recent activity.

### Frequency

Measures how often a customer purchased.

### Monetary

Measures the total amount spent by a customer.

Higher monetary value indicates greater customer value.

---

# 🔄 RFM Workflow

```text
Transaction Data
       ↓
Clean & Preprocess
       ↓
Calculate Purchase Date Metrics
       ↓
Customer-Level Aggregation
       ↓
Recency
Frequency
Monetary
       ↓
RFM Scores
       ↓
Customer Segmentation
       ↓
Business Interpretation
RFM scoring was used to classify customers into behavioral groups such as:

Loyal Customers
Potential Loyalists
At Risk Customers
🤖 Machine Learning

Unsupervised machine learning was applied to automatically identify customer groups.

The selected machine-learning algorithm was:

K-Means Clustering

K-Means groups customers based on similarity in their behavioral characteristics.

The clustering analysis used standardized:

Recency
Monetary

Frequency was examined during customer analysis but had zero variance in the final clustering dataset, so it was not used as an ML clustering feature.

🔵 K-Means Clustering

The K-Means workflow was:

Customer-Level Data
       ↓
Select ML Features
       ↓
Feature Scaling
       ↓
Test Multiple K Values
       ↓
Calculate Inertia
       ↓
Calculate Silhouette Score
       ↓
Select Optimal K
       ↓
Train Final K-Means Model
       ↓
Assign Customer Clusters
Final Model
Algorithm: K-Means
Number of Clusters: 4
Random State: 42
Feature Scaling: StandardScaler
📐 Selecting Number of Clusters

Different values of K were evaluated using Inertia and Silhouette Score.

K	Inertia	Silhouette Score
2	1799.2748	0.3639
3	1119.2419	0.3885
4	736.2535	0.4075
5	625.5366	0.3686
6	521.9351	0.3579
7	449.4407	0.3532
8	382.7668	0.3632

The highest silhouette score was obtained for:

K = 4 with a Silhouette Score of 0.4075

Therefore, 4 clusters were selected for the final segmentation model.

🎯 Final Clusters

The final K-Means model produced four customer groups.

Cluster	Customer Segment	Customers	Customer %	Revenue %
0	High-Value At Risk	312	21.46%	33.13%
1	Low-Value Dormant	370	25.45%	13.95%
2	High-Value Active	368	25.31%	38.59%
3	Active Low-Value	404	27.79%	14.32%
🔎 Customer Cluster Analysis
🟢 Cluster 2 — High-Value Active

Customers: 368

Average Recency: 85.34 days

Average Monetary: ₹317.20

Revenue Contribution: 38.59%

These customers are relatively active and generate high customer value.

They represent the strongest current customer segment.

Recommended Focus
Retention
Loyalty programs
Personalized recommendations
Premium offers
Exclusive benefits
🔴 Cluster 0 — High-Value At Risk

Customers: 312

Average Recency: 270.17 days

Average Monetary: ₹321.17

Revenue Contribution: 33.13%

This is one of the most strategically important groups.

Customers have high monetary value but have not purchased recently.

Recommended Focus
Win-back campaigns
Personalized discounts
Re-engagement
Loyalty incentives
Targeted product recommendations
🔵 Cluster 3 — Active Low-Value

Customers: 404

Average Recency: 77.15 days

Average Monetary: ₹107.23

Revenue Contribution: 14.32%

These customers are relatively active but generate lower monetary value.

Recommended Focus
Cross-selling
Upselling
Product bundles
Personalized recommendations
Free-shipping thresholds
⚪ Cluster 1 — Low-Value Dormant

Customers: 370

Average Recency: 263.75 days

Average Monetary: ₹114.06

Revenue Contribution: 13.95%

These customers show relatively low value and high recency.

Recommended Focus
Cost-effective reactivation
Targeted discounts
Reminder campaigns
Low-cost promotional offers
🧠 PCA Analysis

Principal Component Analysis was used to visualize customer clusters in a two-dimensional space.

PCA Results
Component	Variance
PC1	51.4%
PC2	48.6%
Total	100%

PCA was applied to the two standardized clustering features:

Recency
Monetary

Therefore, the two principal components together explain 100% of the variance.

PCA provides a visual representation of the customer clusters and helps analyze their separation.

💡 Key Business Insights
1. High-Value Active customers generate the highest revenue contribution

The High-Value Active segment contributes approximately:

38.59% of total revenue

This segment should be protected through strong retention and loyalty strategies.

2. High-Value At Risk customers represent a major retention opportunity

This segment contributes approximately:

33.13% of total revenue

Despite their high customer value, their average recency is high.

This makes them an important target for win-back campaigns.

3. Active Low-Value customers have growth potential

These customers are active but generate relatively low monetary value.

Cross-selling and upselling can help increase their customer lifetime value.

4. Low-Value Dormant customers require cost-effective strategies

These customers have lower value and higher recency.

Businesses should avoid excessive marketing spending and instead test low-cost reactivation campaigns.

💼 Business Recommendations
Customer Segment	Strategy	Objective
High-Value Active	Retention & Loyalty	Protect revenue
High-Value At Risk	Win-Back Campaigns	Recover valuable customers
Active Low-Value	Cross-Selling & Upselling	Increase customer value
Low-Value Dormant	Reactivation	Recover inactive customers
🧩 Strategy Framework
High-Value Active

Priority: Very High

Focus on:

Loyalty rewards
Personalized offers
Premium products
Exclusive access
Personalized communication
High-Value At Risk

Priority: Critical

Focus on:

Win-back campaigns
Personalized discounts
Limited-time offers
Re-engagement messages
Product recommendations
Active Low-Value

Priority: High

Focus on:

Cross-selling
Upselling
Product bundles
Category recommendations
Personalized promotions
Low-Value Dormant

Priority: Medium

Focus on:

Reactivation discounts
Reminder campaigns
Low-cost promotions
Personalized recommendations
📊 Interactive Dashboard

A fully interactive Streamlit dashboard was developed to present the customer segmentation results in an easy-to-understand business interface.

The dashboard combines analytical results, machine-learning outputs and business recommendations.

Dashboard Features
📌 Business KPIs
Total Customers
Total Revenue
Average Customer Value
Average Recency
🎯 Customer Segmentation
Customers by segment
Revenue by segment
Segment comparison
📈 Customer Value Analysis
Recency vs Monetary visualization
Customer behavioral analysis
Interactive segment filtering
📊 RFM Analysis
Average Recency
Average Frequency
Average Monetary
RFM Score Distribution
🤖 Machine Learning
K-Means cluster profile
Cluster summary
PCA visualization
💡 Business Intelligence
Key business insights
Segment-specific recommendations
Marketing strategy framework
🛠️ Technology Stack
Technology	Purpose
Python	Core programming
Pandas	Data manipulation
NumPy	Numerical computation
Scikit-learn	Machine Learning
Matplotlib	Visualization
Plotly	Interactive visualization
Streamlit	Dashboard
Jupyter Notebook	Data analysis
Git	Version control
GitHub	Repository management
🔄 Complete Project Workflow
Raw E-Commerce Dataset
        ↓
Data Loading
        ↓
Data Cleaning
        ↓
Data Preprocessing
        ↓
Exploratory Data Analysis
        ↓
Customer-Level Analysis
        ↓
RFM Analysis
        ↓
Feature Engineering
        ↓
Feature Scaling
        ↓
K-Means Clustering
        ↓
Cluster Evaluation
        ↓
Optimal K Selection
        ↓
Final Customer Segmentation
        ↓
PCA Visualization
        ↓
Business Insights
        ↓
Business Recommendations
        ↓
Interactive Streamlit Dashboard
📁 Project Structure
CUSTOMER_SEGMENTATON_ANALYSIS/
│
├── data/
│   ├── raw/
│   └── processed/
│       └── ecommerce_cleaned.csv
│
├── notebooks/
│   └── customer_segmentation_analysis.ipynb
│
├── outputs/
│   ├── customer_segmentation_final.csv
│   ├── cluster_summary.csv
│   ├── customer_strategy.csv
│   └── pca_results.csv
│
├── dashboard/
│   └── app.py
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── customer_segments.png
│   ├── rfm_analysis.png
│   ├── pca_clusters.png
│   └── business_recommendations.png
│
├── README.md
├── requirements.txt
└── .gitignore
▶️ How to Run the Project
Step 1 — Clone the Repository
git clone https://github.com/Meghanaanand2005/E-Commerce-Analytics-Dashboard.git
Step 2 — Navigate to the Project
cd CUSTOMER_SEGMENTATON_ANALYSIS
Step 3 — Install Dependencies
py -3.11 -m pip install -r requirements.txt
Step 4 — Run the Dashboard
py -3.11 -m streamlit run dashboard/app.py

The Streamlit dashboard will open in your browser.

📦 Requirements

The required Python packages are stored in:

requirements.txt

Main dependencies include:

pandas
numpy
scikit-learn
matplotlib
plotly
streamlit
openpyxl
📈 Final Results

The project successfully identified 4 customer segments using K-Means clustering.

Machine Learning Result

Optimal K: 4

Silhouette Score: 0.4075

Customer Distribution
High-Value At Risk: 21.46%
Low-Value Dormant: 25.45%
High-Value Active: 25.31%
Active Low-Value: 27.79%
Revenue Distribution
High-Value Active: 38.59%
High-Value At Risk: 33.13%
Active Low-Value: 14.32%
Low-Value Dormant: 13.95%

The analysis demonstrates that customer behavior can be translated into meaningful business segments that support targeted marketing and retention decisions.

🚀 Future Enhancements

The project can be further enhanced with:

1. Customer Lifetime Value Prediction

Predict future customer revenue and identify customers with the highest long-term potential.

2. Customer Churn Prediction

Develop a supervised machine-learning model to predict customers who are likely to stop purchasing.

3. Advanced Clustering

Compare K-Means with:

DBSCAN
Hierarchical Clustering
Gaussian Mixture Models
4. Product Recommendation System

Build a recommendation engine based on customer purchase history.

5. Automated Data Pipeline

Connect the project to a database or automated data source for regular dashboard updates.

6. Real-Time Dashboard

Deploy the Streamlit application to a cloud platform for real-time business access.

7. Marketing Automation

Connect customer segments to marketing platforms to automatically launch targeted campaigns.

8. Advanced Customer Scoring

Combine RFM, Customer Lifetime Value, engagement and churn probability into a unified customer score.

🏆 Conclusion

This project demonstrates an end-to-end Customer Segmentation and Analytics solution using data analytics, RFM analysis, unsupervised machine learning and business intelligence.

The combination of:

Data Cleaning → EDA → Customer-Level Analysis → RFM → K-Means → PCA → Business Insights → Streamlit Dashboard

provides a complete framework for understanding customer behavior.

The final segmentation helps businesses:

Retain high-value customers
Recover at-risk customers
Increase low-value customer spending
Reactivate dormant customers
Improve marketing effectiveness
Make data-driven customer decisions

The interactive Streamlit dashboard makes the analytical results accessible to business users and provides a practical interface for exploring customer segments.

👩‍💻 Author

Meghana A

Computer Science Engineering
East West Institute of Technology (EWIT)

Areas: Data Analytics | Machine Learning | Customer Segmentation | Business Intelligence

⭐ If you find this project useful, consider giving the repository a star!
