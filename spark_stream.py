import os

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json

spark = (
    SparkSession.builder
    .appName("upi-stream")
    .master("local[2]")
    .config("spark.jars.packages",
            "org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.1,"
            "org.postgresql:postgresql:42.7.4")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("WARN")

schema = """txn_id INT, user_id STRING, merchant_type STRING,
            amount DOUBLE, txn_time STRING, status STRING"""

raw = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", "localhost:9092")
    .option("subscribe", "payments")
    .option("startingOffsets", "earliest")
    .load()
)

payments = (
    raw.select(from_json(col("value").cast("string"), schema).alias("p"))
    .select("p.*")
)

flagged = payments.withColumn("is_suspicious", col("amount") > 4500)


def save_to_postgres(batch, batch_id):
    (batch.write.format("jdbc")
        .option("url", "jdbc:postgresql://localhost:5432/upi_db")
        .option("dbtable", "flagged_transactions")
        .option("user", "postgres")
        .option("password", os.environ["POSTGRES_PASSWORD"])
        .option("driver", "org.postgresql.Driver")
        .mode("append")
        .save())


query = (
    flagged.writeStream
    .foreachBatch(save_to_postgres)
    .option("checkpointLocation", "checkpoint")
    .trigger(availableNow=True)
    .start()
)
query.awaitTermination()
print("Done")