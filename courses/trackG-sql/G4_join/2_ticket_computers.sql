-- The high-priority tickets, with the name of the computer. Columns: the ticket's id, the computer's name, category
SELECT tickets.id, FILLMEIN, category
FROM tickets
JOIN FILLMEIN
WHERE priority = 'high';
