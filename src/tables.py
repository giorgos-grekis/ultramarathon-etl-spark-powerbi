from pyspark.sql.functions import col, year
import spark

data = spark.data


# fact
fact_table = data.select("raceID", "runnerID", "ageCategoryCode", "performance", "finishTime", "averageSpeed") \
    .filter((col("raceID").isNotNull()) | (col("raceID") != "") &
    (col("runnerID").isNotNull()) | (col("runnerID") != "") &
    (col("ageCategoryCode").isNotNull()) | (col("ageCategoryCode") != "ageCategoryCode") &
    (col("finishTime").isNotNull()) | (col("finishTime") != "") &
    (col("averageSpeed").isNotNull()) &
    (col("performance").isNotNull()) | (col("performance") != "performance")) \
    .distinct()
fact_table.createOrReplaceTempView("fact_table")

# race
dimRaceData = data.select("raceID", "raceDate", "raceName", "raceDistance", "raceCountry") \
    .filter((col("raceID").isNotNull()) | (col("raceID") != "") &
    (col("raceDate").isNotNull()) | (col("raceDate") != "") &
    (col("raceName").isNotNull()) | (col("raceName") != "raceName") &
    (col("raceDistance").isNotNull()) | (col("raceDistance") != "raceDistance") &
    (col("raceCountry").isNotNull()) | (col("raceCountry") != "raceCountry")) \
    .distinct()
dimRaceData.createOrReplaceTempView("DimRace")

# runner
dimRunnerData = data.select("runnerID", "runnerBirthYear", "runnerGender", "runnerCountry") \
    .filter((col("runnerID").isNotNull()) | (col("runnerID") != "") &
    (col("runnerBirthYear").isNotNull()) | (col("runnerBirthYear") != "") &
    (col("runnerCountry").isNotNull()) | (col("runnerCountry") != "runnerCountry") &
    (col("runnerGender").isNotNull()) | (col("runnerGender") != "runnerGender")) \
    .distinct()
dimRunnerData.createOrReplaceTempView("DimRunner")

dimAgeCategoryData = data.select("ageCategoryCode", "ageCategoryTitle") \
     .filter((col("ageCategoryCode").isNotNull()) | (col("ageCategoryCode") != "ageCategoryCode") &
    (col("ageCategoryTitle").isNotNull()) | (col("ageCategoryTitle") != "ageCategoryTitle")) \
    .distinct()
dimAgeCategoryData.createOrReplaceTempView("DimAgeCategory")