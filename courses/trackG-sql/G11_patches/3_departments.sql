-- Which department is the most at risk? For EVERY department: its number of computers, its number of missing critical patches,
-- and the missing patches per computer, rounded to 1 decimal. The highest per computer first.
-- Step 1 (the WITH part) is your first query, with the computer's id. Watch out: whole number / whole number stays whole.
WITH missing AS (
  SELECT computers.id AS computer_id
  FROM computers
  FILLMEIN
)
SELECT department, COUNT(DISTINCT computers.id), COUNT(missing.computer_id),
       ROUND(FILLMEIN, 1) AS per_computer
FROM computers
FILLMEIN;
