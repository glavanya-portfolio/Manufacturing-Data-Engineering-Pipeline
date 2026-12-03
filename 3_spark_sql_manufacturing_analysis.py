# Databricks notebook source
# MAGIC %md
# MAGIC Smart Manufacturing Analytics using Spark SQL
# MAGIC
# MAGIC 1. Factory Performance Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.default.silver_factories;

# COMMAND ----------

# MAGIC %md
# MAGIC Production Performance Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE TABLE workspace.default.silver_production;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.default.silver_production
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %md
# MAGIC Factory-wise Production Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     factory_id,
# MAGIC     SUM(produced_units) AS total_production,
# MAGIC     AVG(produced_units) AS average_production,
# MAGIC     COUNT(*) AS total_batches
# MAGIC FROM workspace.default.silver_production
# MAGIC GROUP BY factory_id
# MAGIC ORDER BY total_production DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC Machine-wise Production

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     machine_id,
# MAGIC     COUNT(*) AS total_batches,
# MAGIC     SUM(produced_units) AS total_production,
# MAGIC     ROUND(AVG(produced_units), 2) AS avg_production
# MAGIC FROM workspace.default.silver_production
# MAGIC GROUP BY machine_id
# MAGIC ORDER BY total_production DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC Quality Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE TABLE workspace.default.silver_quality_inspections;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.default.silver_quality_inspections
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %md
# MAGIC Quality Performance Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     factory_id,
# MAGIC     SUM(units_inspected) AS total_inspected,
# MAGIC     SUM(passed_units) AS total_passed,
# MAGIC     SUM(defective_units) AS total_defective,
# MAGIC
# MAGIC     ROUND(
# MAGIC         SUM(passed_units) * 100.0 /
# MAGIC         NULLIF(SUM(units_inspected), 0), 2
# MAGIC     ) AS pass_percentage,
# MAGIC
# MAGIC     ROUND(
# MAGIC         SUM(defective_units) * 100.0 /
# MAGIC         NULLIF(SUM(units_inspected), 0), 2
# MAGIC     ) AS defect_percentage
# MAGIC
# MAGIC FROM workspace.default.silver_quality_inspections
# MAGIC GROUP BY factory_id
# MAGIC ORDER BY defect_percentage DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC Maintenance Cost Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.default.silver_maintenance
# MAGIC LIMIT 5;

# COMMAND ----------

# MAGIC %md
# MAGIC Maintenance and Downtime Analysis

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     factory_id,
# MAGIC     machine_id,
# MAGIC     COUNT(*) AS maintenance_count,
# MAGIC     ROUND(SUM(downtime_hours), 2) AS total_downtime_hours,
# MAGIC     ROUND(SUM(maintenance_cost), 2) AS total_maintenance_cost,
# MAGIC     ROUND(AVG(maintenance_cost), 2) AS avg_maintenance_cost
# MAGIC FROM workspace.default.silver_maintenance
# MAGIC GROUP BY factory_id, machine_id
# MAGIC ORDER BY total_downtime_hours DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC Factory Performance Summary

# COMMAND ----------

# MAGIC %sql
# MAGIC WITH production_summary AS (
# MAGIC     SELECT
# MAGIC         factory_id,
# MAGIC         SUM(produced_units) AS total_production,
# MAGIC         COUNT(*) AS total_batches
# MAGIC     FROM workspace.default.silver_production
# MAGIC     GROUP BY factory_id
# MAGIC ),
# MAGIC
# MAGIC quality_summary AS (
# MAGIC     SELECT
# MAGIC         factory_id,
# MAGIC         SUM(units_inspected) AS total_inspected,
# MAGIC         SUM(passed_units) AS total_passed,
# MAGIC         SUM(defective_units) AS total_defective
# MAGIC     FROM workspace.default.silver_quality_inspections
# MAGIC     GROUP BY factory_id
# MAGIC ),
# MAGIC
# MAGIC maintenance_summary AS (
# MAGIC     SELECT
# MAGIC         factory_id,
# MAGIC         SUM(downtime_hours) AS total_downtime,
# MAGIC         SUM(maintenance_cost) AS total_maintenance_cost
# MAGIC     FROM workspace.default.silver_maintenance
# MAGIC     GROUP BY factory_id
# MAGIC )
# MAGIC
# MAGIC SELECT
# MAGIC     p.factory_id,
# MAGIC     p.total_production,
# MAGIC     p.total_batches,
# MAGIC
# MAGIC     q.total_inspected,
# MAGIC     q.total_passed,
# MAGIC     q.total_defective,
# MAGIC
# MAGIC     ROUND(
# MAGIC         q.total_passed * 100.0 /
# MAGIC         NULLIF(q.total_inspected, 0), 2
# MAGIC     ) AS quality_pass_percentage,
# MAGIC
# MAGIC     ROUND(m.total_downtime, 2) AS total_downtime_hours,
# MAGIC     ROUND(m.total_maintenance_cost, 2) AS maintenance_cost
# MAGIC
# MAGIC FROM production_summary p
# MAGIC LEFT JOIN quality_summary q
# MAGIC     ON p.factory_id = q.factory_id
# MAGIC LEFT JOIN maintenance_summary m
# MAGIC     ON p.factory_id = m.factory_id
# MAGIC ORDER BY p.total_production DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC Gold Layer - Business Ready Factory Performance

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.default.gold_factory_performance
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC WITH production_summary AS (
# MAGIC     SELECT
# MAGIC         factory_id,
# MAGIC         SUM(produced_units) AS total_production,
# MAGIC         COUNT(*) AS total_batches
# MAGIC     FROM workspace.default.silver_production
# MAGIC     GROUP BY factory_id
# MAGIC ),
# MAGIC
# MAGIC quality_summary AS (
# MAGIC     SELECT
# MAGIC         factory_id,
# MAGIC         SUM(units_inspected) AS total_inspected,
# MAGIC         SUM(passed_units) AS total_passed,
# MAGIC         SUM(defective_units) AS total_defective
# MAGIC     FROM workspace.default.silver_quality_inspections
# MAGIC     GROUP BY factory_id
# MAGIC ),
# MAGIC
# MAGIC maintenance_summary AS (
# MAGIC     SELECT
# MAGIC         factory_id,
# MAGIC         SUM(downtime_hours) AS total_downtime,
# MAGIC         SUM(maintenance_cost) AS total_maintenance_cost
# MAGIC     FROM workspace.default.silver_maintenance
# MAGIC     GROUP BY factory_id
# MAGIC )
# MAGIC
# MAGIC SELECT
# MAGIC     p.factory_id,
# MAGIC     p.total_production,
# MAGIC     p.total_batches,
# MAGIC     q.total_inspected,
# MAGIC     q.total_passed,
# MAGIC     q.total_defective,
# MAGIC
# MAGIC     ROUND(q.total_passed * 100.0 /
# MAGIC         NULLIF(q.total_inspected, 0), 2) AS quality_pass_percentage,
# MAGIC
# MAGIC     ROUND(m.total_downtime, 2) AS total_downtime_hours,
# MAGIC     ROUND(m.total_maintenance_cost, 2) AS maintenance_cost
# MAGIC
# MAGIC FROM production_summary p
# MAGIC LEFT JOIN quality_summary q ON p.factory_id = q.factory_id
# MAGIC LEFT JOIN maintenance_summary m ON p.factory_id = m.factory_id;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.default.gold_factory_performance
# MAGIC ORDER BY total_production DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC Validate all Silver and Gold tables

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN workspace.default;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     COUNT(*) AS total_factories,
# MAGIC     SUM(total_production) AS overall_production,
# MAGIC     SUM(total_batches) AS total_batches,
# MAGIC     ROUND(AVG(quality_pass_percentage), 2) AS avg_quality_pass_percentage,
# MAGIC     SUM(total_downtime_hours) AS total_downtime,
# MAGIC     SUM(maintenance_cost) AS total_maintenance_cost
# MAGIC FROM workspace.default.gold_factory_performance;

# COMMAND ----------

# MAGIC %md
# MAGIC