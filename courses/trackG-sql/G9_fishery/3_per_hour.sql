-- How many kilos each boat catches per hour at sea: all its kilos divided by all its hours, rounded to 1 decimal.
-- Only count the trips that sent in a report. The best boat first. Columns: boat name, kilos per hour
-- Step 1 (the WITH part): one row per trip, with its total kilos. Step 2: join that with trips and boats.
WITH per_trip AS (
  SELECT trip_id, FILLMEIN AS kilos
  FROM catches
  FILLMEIN
)
SELECT boats.name, ROUND(SUM(kilos) / SUM(FILLMEIN), 1) AS per_hour
FROM trips
JOIN per_trip ON FILLMEIN
JOIN boats ON trips.boat_id = boats.id
FILLMEIN;
