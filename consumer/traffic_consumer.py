import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, udf, when, current_timestamp
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

# Ensure the project root is in the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Schema for incoming JSON data
schema = StructType([
    StructField("signal_id", StringType(), True),
    StructField("vehicle_count", IntegerType(), True),
    StructField("avg_speed", IntegerType(), True),
    StructField("timestamp", DoubleType(), True)
])

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("TrafficIntelligence") \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Wait for Kafka to be ready
import time
print("⏳ Waiting for Kafka to initialize (15 seconds)...")
time.sleep(15)

kafka_bootstrap_servers = os.environ.get('KAFKA_BOOTSTRAP_SERVERS', 'kafka:29092')

# Read from Kafka with detailed error handling
try:
    df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", kafka_bootstrap_servers) \
        .option("subscribe", "traffic-topic") \
        .option("startingOffsets", "earliest") \
        .load()
except Exception as e:
    print("❌ CRITICAL ERROR: Could not connect to Kafka or load Spark-Kafka jars.")
    print(f"Details: {e}")
    sys.exit(1)

from processing.anomaly import check_sensor_integrity

# Register UDF
anomaly_udf = udf(check_sensor_integrity, StringType())

# Parse JSON values
traffic_df = df.selectExpr("CAST(value AS STRING)") \
    .select(from_json(col("value"), schema).alias("data")) \
    .select("data.*")

# Add Congestion Logic (Native Spark SQL)
traffic_df = traffic_df.withColumn(
    "congestion",
    when((col("vehicle_count") > 80) & (col("avg_speed") < 20), "HIGH")
    .when(col("vehicle_count") > 50, "MEDIUM")
    .otherwise("LOW")
).withColumn(
    "status",
    anomaly_udf(col("signal_id"), col("timestamp"), col("vehicle_count"))
)

# Function to save to SQLite (used in foreachBatch)
def save_to_db(batch_df, batch_id):
    import sqlite3
    db_path = "/app/traffic.db"
    conn = sqlite3.connect(db_path)
    # Convert Spark DF to Pandas and save to SQL
    batch_df.toPandas().to_sql("traffic", conn, if_exists="append", index=False)
    conn.close()

# Sink to SQLite via foreachBatch
query = traffic_df.writeStream \
    .foreachBatch(save_to_db) \
    .start()

print("🚀 Spark Streaming Consumer started. Processing traffic data...")
query.awaitTermination()
