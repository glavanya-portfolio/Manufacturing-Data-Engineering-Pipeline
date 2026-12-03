# Databricks notebook source
# MAGIC %md
# MAGIC Smart Manufacturing Data Engineering Pipeline
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC Read Raw Manufacturing Data

# COMMAND ----------

from pyspark.sql.functions import *

factories_df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .csv("/Volumes/workspace/default/manfacturing_data/factories.csv")

display(factories_df)


# COMMAND ----------

base_path = "/Volumes/workspace/default/manfacturing_data/"

factories_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "factories.csv")
machines_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "machines.csv")
production_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "production.csv")
sensors_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "sensor_readings.csv")
maintenance_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "maintenance.csv")
quality_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "quality_inspections.csv")
materials_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "raw_materials.csv")
usage_df = spark.read.option("header", True).option("inferSchema", True).csv(base_path + "material_usage.csv")

datasets = {
    "Factories": factories_df,
    "Machines": machines_df,
    "Production": production_df,
    "Sensor Readings": sensors_df,
    "Maintenance": maintenance_df,
    "Quality Inspections": quality_df,
    "Raw Materials": materials_df,
    "Material Usage": usage_df
}

for name, df in datasets.items():
    print(name, ":", df.count(), "records")

# COMMAND ----------

# MAGIC %md
# MAGIC Data Quality Assessment

# COMMAND ----------

from pyspark.sql.functions import col, sum, when

for name, df in datasets.items():

    print("\n==========", name, "==========")

    # Column names and data types
    df.printSchema()

    # Missing values count
    null_counts = df.select([
        sum(when(col(c).isNull(), 1).otherwise(0)).alias(c)
        for c in df.columns
    ])

    display(null_counts)

    # Duplicate records count
    duplicate_count = df.count() - df.dropDuplicates().count()

    print("Duplicate records:", duplicate_count)