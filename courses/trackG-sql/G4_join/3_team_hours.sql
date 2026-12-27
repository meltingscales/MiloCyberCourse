-- The total ticket hours of each team: the team of the person who owns the ticket's computer.
-- Columns: team, total hours. You need all three tables: tickets, computers, people.
SELECT team, SUM(hours)
FROM tickets
FILLMEIN;
