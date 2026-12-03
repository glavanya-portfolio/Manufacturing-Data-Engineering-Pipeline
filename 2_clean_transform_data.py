# Databricks notebook source
# MAGIC %md
# MAGIC  Manufacturing Data Cleaning and Transformation
# MAGIC
# MAGIC 1. Load Raw Datasets
# MAGIC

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

# COMMAND ----------

# MAGIC %md
# MAGIC 2. Remove Duplicate Records

# COMMAND ----------

# Store all datasets in a dictionary
datasets = {
    "factories": factories_df,
    "machines": machines_df,
    "production": production_df,
    "sensor_readings": sensors_df,
    "maintenance": maintenance_df,
    "quality_inspections": quality_df,
    "raw_materials": materials_df,
    "material_usage": usage_df
}

# Remove duplicate rows
cleaned_datasets = {}

for name, df in datasets.items():

    before_count = df.count()

    cleaned_df = df.dropDuplicates()

    after_count = cleaned_df.count()

    removed = before_count - after_count

    cleaned_datasets[name] = cleaned_df

    print(
        name,
        "| Before:", before_count,
        "| After:", after_count,
        "| Removed:", removed
    )

# COMMAND ----------

# MAGIC %md
# MAGIC 3. Handle Missing Values

# COMMAND ----------

from pyspark.sql.functions import col, sum, when

for name, df in cleaned_datasets.items():

    print("\nDataset:", name)

    null_summary = df.select([
        sum(when(col(c).isNull(), 1).otherwise(0)).alias(c)
        for c in df.columns
    ])

    display(null_summary)

# COMMAND ----------

for name in ["machines", "production", "maintenance"]:

    df = cleaned_datasets[name]

    print("\n", name.upper())

    for c in df.columns:
        missing = df.filter(col(c).isNull()).count()

        if missing > 0:
            print(c, ":", missing)

# COMMAND ----------

# MAGIC %md
# MAGIC 4. Handle Missing Values

# COMMAND ----------

from pyspark.sql.functions import col, when

# 1. Machines: Fill missing operational status
cleaned_datasets["machines"] = (
    cleaned_datasets["machines"]
    .fillna({"operational_status": "Unknown"})
)

# 2. Production: Fill missing produced units with median
production_median = cleaned_datasets["production"].approxQuantile(
    "produced_units", [0.5], 0.01
)[0]

cleaned_datasets["production"] = (
    cleaned_datasets["production"]
    .fillna({"produced_units": production_median})
)

# 3. Maintenance: Fill missing maintenance cost with median
maintenance_median = cleaned_datasets["maintenance"].approxQuantile(
    "maintenance_cost", [0.5], 0.01
)[0]

cleaned_datasets["maintenance"] = (
    cleaned_datasets["maintenance"]
    .fillna({"maintenance_cost": maintenance_median})
)

print("Missing values handled successfully!")
print("Production median:", production_median)
print("Maintenance median:", maintenance_median)

# COMMAND ----------

from pyspark.sql.functions import col

for name, df in cleaned_datasets.items():

    null_count = 0

    for c in df.columns:
        null_count += df.filter(col(c).isNull()).count()

    print(name, "Remaining missing values:", null_count)

# COMMAND ----------

# MAGIC %md
# MAGIC  5. Save Cleaned Data as Silver Delta Tables

# COMMAND ----------

for name, df in cleaned_datasets.items():

    table_name = f"workspace.default.silver_{name}"

    df.write \
        .format("delta") \
        .mode("overwrite") \
        .saveAsTable(table_name)

    print(f"Saved: {table_name}")

# COMMAND ----------

spark.sql("SHOW TABLES IN workspace.default").show(truncate=False)