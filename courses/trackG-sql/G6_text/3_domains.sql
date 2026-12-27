-- How many old tickets came from each email domain (the part after the @), in lowercase.
-- Table: old_tickets. Columns: the domain, the number of tickets
SELECT LOWER(FILLMEIN) AS domain, COUNT(*)
FROM old_tickets
FILLMEIN;
