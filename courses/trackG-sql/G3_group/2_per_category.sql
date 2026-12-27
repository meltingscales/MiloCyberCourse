-- How many tickets each category has, the biggest number first. Same number? Then by category, A to Z.
-- Table: tickets. Columns: category, the number of tickets
SELECT category, COUNT(*) AS how_many
FROM tickets
GROUP BY FILLMEIN
ORDER BY FILLMEIN;
