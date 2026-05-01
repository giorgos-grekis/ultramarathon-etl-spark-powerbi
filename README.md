# Ultramarathon ETL: Spark & Power BI 🏃‍♂️📊

## 📖 About the Project

This project ingests an unstructured text file containing ultra‑running events (50 km, 50 mi, 100 km, 100 mi) and their participants. Using **Apache Spark** (PySpark), it:

1. Creates a **star‑schema data warehouse** with fact and dimension tables.
2. Produces five analytical reports directly from the warehouse.
3. Exports all tables as CSV files ready to be loaded into **Power BI** for advanced visualisation.

The pipeline is fully automated via a single `spark-submit` command, making it easy to reproduce, extend, or deploy in a production environment

## Tech Stack

- **Data Processing & ETL:** Apache Spark (PySpark)
- **Data Visualization:** Microsoft Power BI
- **Programming Language:** Python

## Prerequisites

- **Apache Spark 3.0** with PySpark configured
- **Python 3.11**
- **Java 11** (required by Spark)
- Optional: **Power BI Desktop** for loading the CSV output and visualising the data

## 📂 Project Structure

- `src/main.py`: The entry point of the PySpark application.
- `results/`: The main output directory generated after execution, which contains:
  - `fact_table/`: The core fact table of the Star Schema.
  - `dimensions/`: The associated dimension tables.
  - `reports/`: Extracted statistical reports answering specific business requirements.

## How to Run

1. **Clone the repository and navigate to the project directory:**
   ```bash
   git clone https://github.com/giorgos-grekis/ultramarathon-etl-spark-powerbi.git
   cd ultramarathon-etl-spark-powerbi
   ```
2. **Execute the Spark application:**
   Ensure you have Apache Spark installed. Run the following command in your terminal to start the ETL pipeline:

   spark-submit src/main.py

3. **Explore the Results:**
   Once the execution is complete, all generated CSV files will be available in the `results/` folder. You can load these files directly into Power BI to explore the data.

## Star Schema Design

![Star Schema Diagram](tables_schema.png)

## 📊 Dashboards & Visualizations

The processed data is visualized using Power BI to provide deep insights into race distributions, runner demographics, and overall performance.

### Global Race Distribution & Demographics

This dashboard provides a geographical overview of race frequencies by country, along with key metrics such as total runners, average finish times, and gender distribution.

![Frequency of Race by Country](frequency_of_race_by_country.png)

### Performance & Runner Analytics

This report section highlights the fastest races across different distances, tracks the participation trends of specific runner demographics over the years, and presents a multidimensional data cube.

![Performance and Analytics](diagram.png)
