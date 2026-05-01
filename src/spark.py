from pyspark.sql import SparkSession
import constants
import schema


# Δημιουργία SparkSessiona
spark = SparkSession.builder \
    .master("local[*]") \
    .appName("Internatianla Association of Ultrarunners - Data Warehouse") \
    .getOrCreate()


# Ανάγνωση των δεδομένων από το αρχείο ("src/raceData.txt")
data = spark.read \
    .option("sep", "|") \
    .schema(schema.schema) \
    .csv(constants.DATA_PATH, header=True)