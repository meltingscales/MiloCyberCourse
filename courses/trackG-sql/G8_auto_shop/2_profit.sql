-- Does each job make money? Profit = the price, minus the hours times the mechanic's hourly_cost, minus the cost of all its parts.
-- The worst job first. Some jobs use no parts: they must be in the list too.
-- Tables: jobs, mechanics, parts. Columns: the job's id, kind, profit
SELECT jobs.id, kind,
       price - FILLMEIN - COALESCE(SUM(FILLMEIN), 0) AS profit
FROM jobs
FILLMEIN;
