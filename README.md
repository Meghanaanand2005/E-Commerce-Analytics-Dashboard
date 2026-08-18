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