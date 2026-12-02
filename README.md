
# Manufacturing Data Engineering Pipeline

## Project Overview
This project demonstrates an end-to-end data engineering pipeline for a manufacturing environment using Databricks, PySpark, Spark SQL, and Delta Lake.

The pipeline processes manufacturing datasets, performs data cleaning and transformation, and generates business-level insights through SQL analysis.

## Technologies Used
- Databricks
- PySpark
- Spark SQL
- Delta Lake
- Python

## Datasets
The project uses 8 manufacturing datasets:
- Factories
- Machines
- Production
- Sensor Readings
- Maintenance
- Quality Inspections
- Raw Materials
- Material Usage

## Project Workflow

1. **Raw Data Ingestion:** Loaded CSV datasets into Databricks.
2. **Data Quality Assessment:** Identified missing values and duplicate records.
3. **Data Cleaning:** Removed duplicates and handled missing values using PySpark.
4. **Data Storage:** Stored cleaned datasets as Delta tables in the Silver layer.
5. **SQL Analysis:** Performed production, quality, and maintenance analysis using Spark SQL.
6. **Gold Layer:** Created a consolidated factory performance table by joining multiple datasets.

## Key Analysis
- Factory-wise production performance
- Machine-wise production analysis
- Quality pass and defect percentages
- Machine maintenance costs and downtime
- Overall factory performance

## Data Architecture

Raw CSV Data → PySpark Data Cleaning → Silver Delta Tables → Spark SQL Analysis → Gold Factory Performance Table

## Final Output
Created a Gold Delta table named `gold_factory_performance` containing consolidated manufacturing KPIs for 5 factories.

## Author
Lavanya G
