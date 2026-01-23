# Brewery Data Analysis

# Overview
This project analyzes real-time brewery data using PostgreSQL, Python, and Power BI to uncover geographic patterns, brewery distribution, and operational insights. The goal is to support data-driven decision-making through an interactive dashboard and a reproducible data pipeline.

# Executive Summary

### Overview of Findings
This analysis examined 143 breweries across 129 cities in the United States, spanning 9 different brewery types. The data reveals a strong geographic concentration of breweries in major metropolitan areas and coastal regions, with noticeable clustering in states such as California, Colorado, and Florida.

Below is an overview page of PowerBI Dashboard that highlights our insights and metrics.
<img width="1290" height="682" alt="image" src="https://github.com/user-attachments/assets/b1841401-4b7d-412d-8d90-6ef2b99e9b71" />


# Business and Stackholders' questions
This anaylsis was conducted to address the following questions:
* How many breweries are currently operating or planned across the U.S.?
* How many cities are served by breweries?
* What types of breweries are most common?
* Where are breweries geographically concentrated?
* Which regions present opportunities for new brewery expansion?
* How does brewery type distribution vary by location?

# Dataset
- [Open Brewery DB](https://www.openbrewerydb.org/breweries)

# Tech Stack
- PostgreSQL - Data querying and Aggregation
- Python (Pandas, MatplotLib, Seaborn, SQLAchemy) - Data ingestion, cleaning, and transformation
- Power BI - Visualization and Dashboard
- Git - Version Control and Documentation

# Data Pipeline
### 1. Data Collection
* Extracted brewery data from the Open Brewery DB API
### 2. Data Ingestion
* Loaded raw data directly into PostgreSQL Database
### 3. Data Cleanin & Exploration
* Handled missing and duplicated values
* Filtered latitude and longtitude values
* Transformed data types for further analysis
### 4. Analysis & EDA
* Visualized geographics and distributions through ScatterPlot & ScatterMap
* Aggregated metrics using SQL & Pandas
### 5. Visualization
* Published Power BI Dashboard to better communicate the findings

# Insights Deep Dive
### Overall Brewery Landscape
* Total Breweries: 143
* Total Cities: 129
* Total Brewery Types: 9

<img width="1247" height="117" alt="image" src="https://github.com/user-attachments/assets/79142a1b-d770-43be-b094-827e24bb6a1d" />

### Geographic Distribution
* Breweries are clustered around major cities and urban regions
* Coastal and central states show higher brewery density
* States like **California and Colorado** stand out as strong brewery hubs

<img width="718" height="332" alt="image" src="https://github.com/user-attachments/assets/1c565052-8ba2-46f8-880c-35fa0a1df0a9" />
<img width="917" height="532" alt="image" src="https://github.com/user-attachments/assets/e912907d-4032-4b4e-bcee-611984d24705" />

### Brewery Contribution
* Micro and planning breweries make up a significant portion of the dataset
* Fewer large or specialized breweries exist, suggesting:
  * High competition in small-scale brewing

<img width="543" height="534" alt="image" src="https://github.com/user-attachments/assets/66dc6318-aaf6-4984-af7d-2f0a84376fae" />
    
# Recommendations:
Based on our analysis and findings, we would propose the following strategies:
* Target underrepresented cities for brewery expansion to reduce competition
* Leverage geographic clustering to optimize supply chains and distribution
* Monitor planning breweries to anticipate future market saturation
* Use location data to guide marketing and regional partnerships

# Future Improvements
* Add time-based analysis if historical data becomes available
* Integrate sales or production data for deeper business insights
* Deploy an automated ETL pipeline for continuous data updates
* Enhance dashboard with state-level comparisons and drill-throughs

# License

This project is licensed under the [Open Source Initiative (OSI)](https://opensource.org/) approved GNU General Public License v3.0 License - see the [LICENSE.txt](LICENSE.txt) file for details.<br>
