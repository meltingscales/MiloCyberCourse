-- Every critical patch that is missing on a computer. The capitals in severity differ: use LOWER.
-- Tables: computers, patches, installed. Columns: the computer's name, the patch's name
SELECT computers.name, patches.name
FROM computers
CROSS JOIN FILLMEIN
LEFT JOIN installed ON installed.computer_id = computers.id AND FILLMEIN
WHERE LOWER(severity) = FILLMEIN;
