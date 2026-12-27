-- EVERY computer with its owner's name, or 'nobody' if it has no owner. Columns: the computer's name, the owner
SELECT computers.name, COALESCE(FILLMEIN)
FROM computers
FILLMEIN people ON computers.owner_id = people.id;
