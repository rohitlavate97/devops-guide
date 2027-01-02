import sys

from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.dynamicframe import DynamicFrame

from pyspark.context import SparkContext
from pyspark.sql import functions as F


# ============================================================
# AWS GLUE ETL JOB - Orders Sales Data Processing
#
# This script reads raw order data from the Glue Data Catalog,
# performs data cleaning and enrichment transformations, and
# writes the processed data to S3 in Parquet format
# partitioned by category.
# ============================================================


# ============================================================
# STEP 0: Initialise Glue Job
# ============================================================

# getResolvedOptions parses command-line arguments passed by Glue.
# Every Glue job automatically receives JOB_NAME.
# We can add custom arguments here (e.g., ENV, output_path).

args = getResolvedOptions(sys.argv, ["JOB_NAME", "ENV"])


# SparkContext is the entry point to all Spark functionality.
# It represents the connection to a Spark cluster and is used to
# create RDDs, accumulators, and broadcast variables.

sc = SparkContext()


# GlueContext wraps the SparkContext and provides additional
# Glue-specific methods for reading/writing data from sources
# like S3, JDBC, Data Catalog, DynamoDB, etc.

glueContext = GlueContext(sc)


# SparkSession is the unified entry point for Spark SQL.
# We get it from GlueContext so it is properly configured
# with Glue settings.

spark = glueContext.spark_session


# Job object tracks the state of the Glue job (start, end, bookmarks).
# job.init() registers the job and enables job bookmarking if configured.

job = Job(glueContext)
job.init(args["JOB_NAME"], args)


# ============================================================
# STEP 1: Read Data from Glue Data Catalog
# ============================================================

# create_dynamic_frame.from_catalog() reads data using metadata
# (schema, S3 location, format) stored in the Glue Data Catalog.
#
# This is why we ran the Crawler first - it registered the table metadata.
#
# DynamicFrame is Glue's own data structure (similar to Spark DataFrame)
# but it handles schema inconsistencies better.

dynamic_frame = glueContext.create_dynamic_frame.from_catalog(
    database="gds-aws-db",
    table_name="gds_sales_data",
    transformation_ctx="dynamic_frame"
)


# Convert DynamicFrame to Spark DataFrame for richer transformation APIs.
# Spark DataFrame gives us access to functions like withColumn, groupBy,
# window functions, SQL queries, etc.

df = dynamic_frame.toDF()


# ============================================================
# STEP 2: Data Profiling - Understand What We Read
# ============================================================

# Before transforming, always inspect the data to verify the read was
# successful and understand the shape of the dataset.


# Count total number of rows ingested

total_rows = df.count()

print("=" * 60)
print(f"TOTAL RECORDS READ FROM CATALOG: {total_rows}")
print("=" * 60)


# Print the schema - shows column names, data types, and nullability.
# This helps verify that the Crawler inferred the correct types.

print("\nSCHEMA OF THE SOURCE DATA:")
df.printSchema()


# Print list of all column names for quick reference

print(f"\nCOLUMN NAMES ({len(df.columns)} columns):")

for i, col_name in enumerate(df.columns, 1):
    print(f"  {i}. {col_name}")


# Show first 5 sample rows so we can visually verify the data

print("\nSAMPLE DATA (First 5 rows):")
df.show(5, truncate=False)


# ============================================================
# STEP 3: Data Cleaning
# ============================================================


# 3a. Remove duplicate orders based on order_id.
#
# If both CSV files have overlapping order_ids, this ensures
# only one record per order.

df = df.dropDuplicates(["order_id"])


# 3b. Drop rows where critical business columns are null.
#
# Orders without an ID, customer, product, or total amount
# are unusable.

df = df.dropna(
    subset=[
        "order_id",
        "customer_name",
        "product",
        "total_amount"
    ]
)


# ============================================================
# STEP 4: Data Standardisation
# ============================================================

# initcap() capitalises the first letter of each word.
# Example: "rahul sharma" -> "Rahul Sharma"
#
# upper() converts the entire string to uppercase.
# Example: "Electronics" -> "ELECTRONICS"
#
# Standardising text ensures consistent values for filtering
# and reporting.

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


# ============================================================
# STEP 5: Data Enrichment - Add Derived Columns
# ============================================================


# 5a. Parse the order_date string into a proper DATE type.
#
# to_date() converts a string column to DateType using
# the given date format.
#
# This enables date-based operations like extracting year/month.

df = df.withColumn(
    "order_date",
    F.to_date(F.col("order_date"), "yyyy-MM-dd")
)


# 5b. Extract year, month, day into separate columns.
#
# Useful for time-based analysis, partitioning, and reporting.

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


# 5c. Create a discount_tier column based on order total_amount.
#
# F.when().when().otherwise() works like IF-ELSE-IF-ELSE in SQL.
#
# This categorises orders into spending tiers for business analytics.

df = df.withColumn(
    "discount_tier",
    F.when(F.col("total_amount") >= 10000, "PLATINUM")
     .when(F.col("total_amount") >= 5000, "GOLD")
     .when(F.col("total_amount") >= 2000, "SILVER")
     .otherwise("BRONZE")
)


# 5d. Add a processing timestamp so downstream consumers know
# when this ETL job last processed the data.

df = df.withColumn(
    "processed_at",
    F.current_timestamp()
)


# ============================================================
# STEP 6: Post-Transformation Data Profiling
# ============================================================

# Verify the transformations and inspect the final output
# before writing.

transformed_rows = df.count()

print("\n" + "=" * 60)

print(
    f"RECORDS AFTER TRANSFORMATION: {transformed_rows}"
)

print(
    f"RECORDS DROPPED DURING CLEANING: "
    f"{total_rows - transformed_rows}"
)

print("=" * 60)


# Print the enriched schema - should now include new columns
#
# order_year, order_month, order_day, discount_tier, processed_at

print("\nFINAL SCHEMA (After Transformations):")
df.printSchema()


print(f"\nFINAL COLUMN NAMES ({len(df.columns)} columns):")

for i, col_name in enumerate(df.columns, 1):
    print(f"  {i}. {col_name}")


# Show 5 sample rows of the final transformed data

print("\nFINAL TRANSFORMED DATA (Sample 5 rows):")
df.show(5, truncate=False)


# ============================================================
# STEP 7: Write Processed Data to S3
# ============================================================

# Convert Spark DataFrame back to Glue DynamicFrame for writing.
#
# Glue's write methods work with DynamicFrames and offer features
# like job bookmarking and automatic format handling.

output_dynamic_frame = DynamicFrame.fromDF(
    df,
    glueContext,
    "output_dynamic_frame"
)


# Write output as Parquet format, partitioned by "category".
#
# Why Parquet?
# - Columnar storage format -> faster analytical queries.
# - Built-in compression -> smaller file sizes on S3.
# - Schema is embedded in the file -> self-describing.
#
# Why partition by category?
# - Creates sub-folders like category=ELECTRONICS/,
#   category=BOOKS/, etc.
# - Queries filtering by category only scan relevant partitions.
# - Significantly reduces cost and time for Athena/Redshift queries.
#
# connection_type="s3" tells Glue to write to Amazon S3.
# The path is the target S3 location for the output files.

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


# ============================================================
# STEP 8: Commit the Job
# ============================================================

# job.commit() signals that the job completed successfully.
#
# If job bookmarking is enabled, it saves the checkpoint so
# the next run can track previously processed data.

job.commit()

print("\nGlue ETL job completed successfully!")