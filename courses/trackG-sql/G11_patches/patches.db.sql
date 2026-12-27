-- Practice data (made up). You don't need to change this file: every query starts from a fresh copy of it.
CREATE TABLE computers (
  id         INTEGER PRIMARY KEY,
  name       TEXT,
  department TEXT,
  owner      TEXT                                -- NULL: nobody owns it
);
CREATE TABLE patches (
  id       INTEGER PRIMARY KEY,
  name     TEXT,
  severity TEXT,                                 -- critical or normal, but the capitals differ
  released TEXT
);
-- One row for each patch that is on a computer. A patch that's missing has no row.
CREATE TABLE installed (
  computer_id  INTEGER REFERENCES computers(id),
  patch_id     INTEGER REFERENCES patches(id),
  installed_on TEXT
);

INSERT INTO computers VALUES
  (1, 'PC-201', 'IT', NULL),
  (2, 'PC-202', 'Sales', NULL),
  (3, 'PC-203', 'Support', NULL),
  (4, 'PC-204', 'Finance', NULL),
  (5, 'PC-205', 'Finance', 'Iris Sato'),
  (6, 'PC-206', 'Sales', 'Hugo Berg'),
  (7, 'PC-207', 'Finance', 'Grace Weber'),
  (8, 'PC-208', 'IT', 'Liam Berg'),
  (9, 'PC-209', 'IT', 'Maya Martin'),
  (10, 'PC-210', 'Support', 'Dev Lopez'),
  (11, 'PC-211', 'Finance', 'Kira Walsh'),
  (12, 'PC-212', 'IT', 'Ana Martin'),
  (13, 'PC-213', 'Support', 'Jonas Walsh');

INSERT INTO patches VALUES
  (1, 'VPN fix', 'critical', '2026-10-22'),
  (2, 'printing fix', 'normal', '2026-11-12'),
  (3, 'zip tool fix', 'Critical', '2026-11-26'),
  (4, 'network driver fix', 'normal', '2026-11-07'),
  (5, 'office fix', 'CRITICAL', '2026-10-26'),
  (6, 'browser fix', 'Normal', '2026-11-17');

INSERT INTO installed VALUES
  (1, 1, '2026-10-26'),
  (1, 2, '2026-11-21'),
  (1, 4, '2026-11-15'),
  (1, 5, '2026-11-20'),
  (1, 6, '2026-11-30'),
  (2, 1, '2026-10-24'),
  (2, 2, '2026-11-13'),
  (2, 4, '2026-11-24'),
  (2, 5, '2026-11-26'),
  (2, 6, '2026-11-27'),
  (3, 1, '2026-11-05'),
  (3, 2, '2026-11-15'),
  (3, 3, '2026-12-01'),
  (3, 4, '2026-11-11'),
  (3, 5, '2026-11-17'),
  (3, 6, '2026-11-30'),
  (4, 2, '2026-11-26'),
  (4, 3, '2026-11-28'),
  (4, 4, '2026-11-19'),
  (5, 2, '2026-11-20'),
  (5, 3, '2026-11-30'),
  (5, 4, '2026-11-07'),
  (5, 5, '2026-11-21'),
  (5, 6, '2026-11-25'),
  (6, 1, '2026-10-29'),
  (7, 1, '2026-11-22'),
  (7, 2, '2026-11-25'),
  (7, 3, '2026-12-01'),
  (7, 4, '2026-11-08'),
  (7, 5, '2026-11-17'),
  (7, 6, '2026-11-29'),
  (8, 1, '2026-10-26'),
  (8, 2, '2026-11-15'),
  (8, 3, '2026-11-29'),
  (8, 4, '2026-11-10'),
  (8, 5, '2026-11-18'),
  (8, 6, '2026-11-18'),
  (9, 1, '2026-11-07'),
  (9, 2, '2026-11-15'),
  (9, 3, '2026-11-28'),
  (9, 4, '2026-11-21'),
  (9, 5, '2026-11-04'),
  (9, 6, '2026-11-20'),
  (10, 1, '2026-11-27'),
  (10, 2, '2026-11-24'),
  (10, 6, '2026-11-30'),
  (11, 1, '2026-11-23'),
  (11, 2, '2026-11-27'),
  (11, 3, '2026-11-29'),
  (11, 4, '2026-11-19'),
  (11, 5, '2026-11-13'),
  (11, 6, '2026-11-22'),
  (12, 1, '2026-11-05'),
  (12, 2, '2026-11-17'),
  (12, 3, '2026-11-29'),
  (12, 4, '2026-11-28'),
  (12, 5, '2026-11-15'),
  (12, 6, '2026-11-24'),
  (13, 2, '2026-11-16'),
  (13, 3, '2026-11-30');
