# Όνομα:    Γεώργιος
# Επώνυμο:  Γρέκης
# Α/Μ:      p3312402

import queries
import constants
import spark
import tables

s = spark.spark

tables.fact_table.coalesce(1).write.csv(f"{constants.ROOT_OUTPUT_DIRECTORY}/fact_table", header=True, mode="overwrite")
tables.dimRaceData.coalesce(1).write.csv(f"{constants.DIMENSIONS_PATH}/dimRaceData", header=True, mode="overwrite")
tables.dimRunnerData.coalesce(1).write.csv(f"{constants.DIMENSIONS_PATH}/dimRunnerData", header=True, mode="overwrite")
tables.dimAgeCategoryData.coalesce(1).write.csv(f"{constants.DIMENSIONS_PATH}/dimAgeCategoryData", header=True, mode="overwrite")



# Αναφορά: Αριθμός αγώνων ανά χώρα και έτος
race_count_by_country_year = s.sql(queries.report_1)
race_count_by_country_year.coalesce(1).write.csv(f"{constants.DESTINATION_REPORTS_PATH}/report_1", header=True, mode="overwrite")


#  Αναφορά: Μέσος χρόνος τερματισμού ανά ηλικιακή κατηγορία στους αγώνες 50km
avg_finish_time_by_age_category_50km = s.sql(queries.report_2)
avg_finish_time_by_age_category_50km.coalesce(1).write.csv(f"{constants.DESTINATION_REPORTS_PATH}/report_2", header=True, mode="overwrite")


# Αναφορά: Αριθμός Ελλήνων δρομέων ανά έτος
greek_runners_by_year = s.sql(queries.report_3)
greek_runners_by_year.coalesce(1).write.csv(f"{constants.DESTINATION_REPORTS_PATH}/report_3", header=True, mode="overwrite")

# Αναφορά: Πιο γρήγορος αγώνας για κάθε απόσταση
fastest_races_by_distance = s.sql(queries.report_4)
fastest_races_by_distance.coalesce(1).write.csv(f"{constants.DESTINATION_REPORTS_PATH}/report_4", header=True, mode="overwrite")


# Κύβος δεδομένων: Αριθμός συμμετοχών ανά χώρα, απόσταση και φύλο
data_cube = s.sql(queries.report_5)
data_cube.coalesce(1).write.csv(f"{constants.DESTINATION_REPORTS_PATH}/report_5", header=True, mode="overwrite")



s.stop()