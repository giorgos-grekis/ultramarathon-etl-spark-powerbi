report_1 = """
    SELECT 
        r.raceCountry AS Country, 
        YEAR(r.raceDate) AS Year, 
        COUNT(r.raceID) AS Number_Of_Matches
    FROM DimRace r
    GROUP BY Country, Year
    ORDER BY Country ASC, Year ASC
"""

report_2 = """
 SELECT 
        a.ageCategoryTitle AS Age_Category, 
        AVG(f.finishTime) AS Avg_Termination_Time
    FROM fact_table f
    JOIN DimRace r ON f.raceID = r.raceID
    JOIN DimAgeCategory a ON f.ageCategoryCode = a.ageCategoryCode
    WHERE r.raceDistance = '50km'
    GROUP BY Age_Category
    ORDER BY Age_Category ASC
"""

# queries.py
report_3 = """
    SELECT YEAR(r.raceDate) AS Year,
    COUNT(DISTINCT d.runnerID) AS Number_Of_Runners
    FROM fact_table f
    JOIN DimRunner d ON f.runnerID = d.runnerID
    JOIN DimRace r ON f.raceID = r.raceID
    WHERE d.runnerCountry = 'GRE'
    GROUP BY Year
    ORDER BY Year ASC
"""



report_4 = """
    WITH avg_speed_per_race AS (
        SELECT 
            r.raceDistance,
            r.raceName,
            AVG(f.averageSpeed) AS avgSpeed
        FROM fact_table f
        JOIN DimRace r ON f.raceID = r.raceID
        GROUP BY r.raceDistance, r.raceName
    )
    SELECT 
        raceDistance, 
        raceName, 
        avgSpeed
    FROM avg_speed_per_race
    WHERE (raceDistance, avgSpeed) IN (
        SELECT raceDistance, MAX(avgSpeed)
        FROM avg_speed_per_race
        GROUP BY raceDistance
    )
    ORDER BY raceDistance
"""


report_5 = """
    SELECT 
        r.raceCountry, 
        r.raceDistance, 
        d.runnerGender, 
        COUNT(*) AS numParticipants
    FROM fact_table f
    JOIN DimRace r ON f.raceID = r.raceID
    JOIN DimRunner d ON f.runnerID = d.runnerID
    GROUP BY CUBE(r.raceCountry, r.raceDistance, d.runnerGender)
    ORDER BY r.raceCountry, r.raceDistance, d.runnerGender
"""

