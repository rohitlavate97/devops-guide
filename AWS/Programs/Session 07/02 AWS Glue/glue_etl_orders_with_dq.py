
import sys

from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.dynamicframe import DynamicFrame
from awsgluedq.transforms import EvaluateDataQuality

from pyspark.context import SparkContext
from pyspark.sql import functions as F


# ============================================================
# AWS GLUE ETL JOB - Orders Sales Data Processing WITH DATA QUALITY
# ============================================================
#
# This script is the same ETL pipeline as glue_etl_orders.py
# but with an added DATA QUALITY (DQ) step using EvaluateDataQuality.
#
# Data Quality checks validate your data BEFORE transformations
# so you can catch issues early - missing values, unexpected
# ranges, duplicate IDs, wrong row counts, etc.
#
# DQ Rules are written in DQDL (Data Quality Definition Language),
# AWS Glue's built-in rule language.
#
# ============================================================


# ------------------------------------------------------------
# STEP 0: Initialise Glue Job
# ------------------------------------------------------------

args = getResolvedOptions(sys.argv, ["JOB_NAME"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args["JOB_NAME"], args)


# ------------------------------------------------------------
# STEP 1: Read Data from Glue Data Catalog
# ------------------------------------------------------------

dynamic_frame = glueContext.create_dynamic_frame.from_catalog(
    database="gds-awsm-db",
    table_name="gds_sales_data",
    transformation_ctx="dynamic_frame"
)

df = dynamic_frame.toDF()


# ------------------------------------------------------------
# STEP 2: Data Profiling - Understand What We Read
# ------------------------------------------------------------

total_rows = df.count()

print("=" * 60)
print(f"TOTAL RECORDS READ FROM CATALOG: {total_rows}")
print("=" * 60)

print("\nSCHEMA OF THE SOURCE DATA:")
df.printSchema()

print(f"\nCOLUMN NAMES ({len(df.columns)} columns):")

for i, col_name in enumerate(df.columns, 1):
    print(f"  {i}. {col_name}")

print("\nSAMPLE DATA (First 5 rows):")
df.show(5, truncate=False)


# ============================================================
# STEP 2.5: DATA QUALITY CHECKS
# ============================================================
#
# EvaluateDataQuality runs DQDL rules against a DynamicFrame
# and returns a SINGLE DynamicFrame with one row per rule
# showing pass/fail results.
#
# ------------------------------------------------------------
# DQDL RULE TYPES EXPLAINED
# ------------------------------------------------------------
#
# RowCount
#   Checks total number of rows in the dataset.
#   Use to ensure the source isn't empty or truncated.
#
# IsComplete
#   Checks that a column has NO null/missing values.
#   Use for mandatory fields like order_id, customer_name.
#
# IsUnique
#   Checks that all values in a column are distinct.
#   Use for primary key columns like order_id.
#
# ColumnValues
#   Checks that column values meet a condition.
#   Supports: >, <, >=, <=, between, in [...], matches "regex"
#   Use for range validation, allowed values, format checks.
#
# Completeness
#   Checks the PERCENTAGE of non-null values (0.0 to 1.0).
#   Example: Completeness "email" >= 0.95 means at least 95%
#   of rows must have a non-null email.
#
# ColumnDataType
#   Checks that column values match an expected data type.
#
# ColumnLength
#   Checks string length of column values.
#
# ============================================================


# Define the DQDL ruleset as a multi-line string.
# Each rule is separated by a comma inside the Rules = [ ... ] block.

DATA_QUALITY_RULESET = """
    Rules = [
        RowCount > 50,
        IsComplete "order_id",
        IsComplete "customer_name",
        IsComplete "product",
        IsComplete "total_amount",
        IsUnique "order_id",
        ColumnValues "total_amount" > 0,
        ColumnValues "quantity" between 1 and 100,
        Completeness "shipping_city" >= 0.90,
        Completeness "payment_mode" >= 0.95
    ]
"""


# ------------------------------------------------------------
# Evaluate Data Quality Rules
# ------------------------------------------------------------
#
# Parameters:
#
# frame
#   The DynamicFrame to evaluate (raw source data)
#
# ruleset
#   The DQDL rules string defined above
#
# publishing_options
#   Controls where DQ results are published:
#
#   dataQualityEvaluationContext
#       A label for identifying results in the Glue console
#       under the "Data quality" tab of the job.
#
#   enableDataQualityCloudWatchMetrics
#       If True, publishes pass/fail metrics to CloudWatch
#       for monitoring and alerting.
#
#   enableDataQualityResultsPublishing
#       If True, publishes results to the Glue Data Catalog
#       so you can view them on the table's Data Quality tab.
#
# EvaluateDataQuality.apply() returns a SINGLE DynamicFrame
# with one row per rule (not a dictionary).
#
# publishing_options values must be Python booleans (True/False),
# NOT strings.
#
# ------------------------------------------------------------

dq_results = EvaluateDataQuality.apply(
    frame=dynamic_frame,
    ruleset=DATA_QUALITY_RULESET,
    publishing_options={
        "dataQualityEvaluationContext": "orders_dq_check",
        "enableDataQualityCloudWatchMetrics": True,
        "enableDataQualityResultsPublishing": True
    }
)


# ------------------------------------------------------------
# Extract and Display DQ Results
# ------------------------------------------------------------
#
# The result is a DynamicFrame containing one row per rule
# with columns:
#
# Rule
#   The DQDL rule text
#
# Outcome
#   "Passed" or "Failed"
#
# FailureReason
#   Why it failed (empty if passed)
#
# EvaluatedMetrics
#   The actual metric value computed
#
# ------------------------------------------------------------

# Convert the DQ results DynamicFrame directly to Spark DataFrame

dq_results_df = dq_results.toDF()

print("\n" + "=" * 60)
print("DATA QUALITY CHECK RESULTS")
print("=" * 60)

dq_results_df.show(truncate=False)


# Count how many rules passed vs failed

total_rules = dq_results_df.count()

passed_rules = dq_results_df.filter(
    dq_results_df["Outcome"] == "Passed"
).count()

failed_rules = total_rules - passed_rules

print(
    f"\nDQ SUMMARY: {passed_rules}/{total_rules} rules PASSED, "
    f"{failed_rules} FAILED"
)


# ------------------------------------------------------------
# Optional: FAIL the job if any DQ rule fails
# ------------------------------------------------------------
#
# Uncomment the block below if you want the job to STOP
# when data quality is bad, preventing bad data from
# reaching the output zone.
#
# ------------------------------------------------------------

# if failed_rules > 0:
#     failed_details = dq_results_df.filter(
#         dq_results_df["Outcome"] == "Failed"
#     )
#
#     print("\n❌ FAILED RULES:")
#     failed_details.show(truncate=False)
#
#     raise Exception(
#         f"Data Quality check failed! {failed_rules} out of "
#         f"{total_rules} rules failed. "
#         "Fix the source data before re-running the job."
#     )


print(
    "\n✅ All Data Quality checks evaluated. "
    "Proceeding with transformations...\n"
)


# ------------------------------------------------------------
# STEP 3: Data Cleaning
# ------------------------------------------------------------

df = df.dropDuplicates(["order_id"])

df = df.dropna(
    subset=[
        "order_id",
        "customer_name",
        "product",
        "total_amount"
    ]
)


# ------------------------------------------------------------
# STEP 4: Data Standardisation
# ------------------------------------------------------------

df = df.withColumn(
    "customer_name",
    F.initcap(F.col("customer_name"))
)

df = df.withColumn(
    "shipping_city",
    F.initcap(F.col("shipping_city"))
)

df = df.withColumn(
    "category",
    F.upper(F.col("category"))
)

df = df.withColumn(
    "order_status",
    F.upper(F.col("order_status"))
)


# ------------------------------------------------------------
# STEP 5: Data Enrichment - Add Derived Columns
# ------------------------------------------------------------

df = df.withColumn(
    "order_date",
    F.to_date(F.col("order_date"), "yyyy-MM-dd")
)

df = df.withColumn(
    "order_year",
    F.year(F.col("order_date"))
)

df = df.withColumn(
    "order_month",
    F.month(F.col("order_date"))
)

df = df.withColumn(
    "order_day",
    F.dayofmonth(F.col("order_date"))
)


# Create discount tier based on total amount

df = df.withColumn(
    "discount_tier",
    F.when(F.col("total_amount") >= 10000, "PLATINUM")
     .when(F.col("total_amount") >= 5000, "GOLD")
     .when(F.col("total_amount") >= 2000, "SILVER")
     .otherwise("BRONZE")
)


# Add processing timestamp

df = df.withColumn(
    "processed_at",
    F.current_timestamp()
)


# ------------------------------------------------------------
# STEP 6: Post-Transformation Data Profiling
# ------------------------------------------------------------

transformed_rows = df.count()

print("\n" + "=" * 60)

print(f"RECORDS AFTER TRANSFORMATION: {transformed_rows}")

print(
    f"RECORDS DROPPED DURING CLEANING: "
    f"{total_rows - transformed_rows}"
)

print("=" * 60)


print("\nFINAL SCHEMA (After Transformations):")
df.printSchema()


print(f"\nFINAL COLUMN NAMES ({len(df.columns)} columns):")

for i, col_name in enumerate(df.columns, 1):
    print(f"  {i}. {col_name}")


print("\nFINAL TRANSFORMED DATA (Sample 5 rows):")
df.show(5, truncate=False)


# ------------------------------------------------------------
# STEP 7: Write Processed Data to S3
# ------------------------------------------------------------

output_dynamic_frame = DynamicFrame.fromDF(
    df,
    glueContext,
    "output_dynamic_frame"
)

glueContext.write_dynamic_frame.from_options(
    frame=output_dynamic_frame,
    connection_type="s3",
    connection_options={
        "path": "s3://aws-mastery-gds-de/output-zn/sales_data_processed/",
        "partitionKeys": ["category"]
    },
    format="parquet",
    transformation_ctx="s3_output"
)


# ------------------------------------------------------------
# STEP 8: Commit the Job
# ------------------------------------------------------------

job.commit()

print(
    "\n✅ Glue ETL job with Data Quality checks "
    "completed successfully!"
)
