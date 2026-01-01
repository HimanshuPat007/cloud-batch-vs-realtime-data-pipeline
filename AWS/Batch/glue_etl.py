"""
AWS Glue Batch ETL Job
Reads raw data from S3, transforms it, and writes processed data back to S3
"""

import sys
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

args = getResolvedOptions(sys.argv, ['JOB_NAME'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Read raw data
input_df = spark.read.option("header", "true") \
    .csv("s3://your-bucket/raw/events/")

# Simple transformation
clean_df = input_df.filter(input_df["event_type"].isNotNull())

# Write processed data
clean_df.write.mode("overwrite") \
    .parquet("s3://your-bucket/processed/events/")

job.commit()
