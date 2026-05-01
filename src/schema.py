from pyspark.sql.types import StructType,StructField, IntegerType, DateType, StringType, DecimalType

schema = StructType([
    StructField("raceID", IntegerType(), False),
    StructField("raceDate", DateType(), False),
    StructField("raceName", StringType(), False),
    StructField("raceDistance", StringType(), False),
    StructField("raceCountry", StringType(), False),
    StructField("runnerID", IntegerType(), False),
    StructField("runnerBirthYear", IntegerType(), False),
    StructField("runnerGender", StringType(), False),
    StructField("runnerCountry", StringType(), False),
    StructField("ageCategoryCode", StringType(), False),
    StructField("ageCategoryTitle", StringType(), False),
    StructField("performance", StringType(), False),
    StructField("finishTime", DecimalType(4, 2), False),
    StructField("averageSpeed", DecimalType(5, 3), False),
])

# Schema DimRace 
dimRaceSchema = StructType([
    StructField("raceID", IntegerType(), False),
    StructField("raceDate", DateType(), False),
    StructField("raceName", StringType(), False),
    StructField("raceDistance", StringType(), False),
    StructField("raceCountry", StringType(), False)
])

# Schema DimRunner 
dimRunnerSchema = StructType([
    StructField("runnerID", IntegerType(), False),
    StructField("runnerBirthYear", IntegerType(), False),
    StructField("runnerGender", StringType(), False),
    StructField("runnerCountry", IntegerType(), False)
])

# Schema DimAgeCategory 
dimAgeCategorySchema = StructType([
    StructField("ageCategoryCode", StringType(), False),
    StructField("ageCategoryTitle", StringType(), False)
])

# Schema FactPerformance 
factPerformanceSchema = StructType([
    StructField("raceID", IntegerType(), False),
    StructField("runnerID", IntegerType(), False),
    StructField("ageCategoryCode", StringType(), False),
    StructField("performance", StringType(), False),
    StructField("finishTime", DecimalType(4, 2), False),
    StructField("averageSpeed", DecimalType(5, 3), False)
])
