-- Practice data (made up). You don't need to change this file: every query starts from a fresh copy of it.
CREATE TABLE people (
  id    INTEGER PRIMARY KEY,
  name  TEXT,
  team  TEXT,
  email TEXT
);
CREATE TABLE computers (
  id           INTEGER PRIMARY KEY,
  name         TEXT,
  os           TEXT,
  disk_free_gb INTEGER,
  owner_id     INTEGER REFERENCES people(id)     -- NULL: nobody owns it
);
CREATE TABLE tickets (
  id          INTEGER PRIMARY KEY,
  computer_id INTEGER REFERENCES computers(id),
  category    TEXT,
  priority    TEXT,
  hours       REAL,                              -- time spent on it
  opened      TEXT
);
-- Copied from an old spreadsheet, so every column except id is text, and it is messy.
CREATE TABLE old_tickets (
  id     INTEGER PRIMARY KEY,
  team   TEXT,
  email  TEXT,
  note   TEXT,
  hours  TEXT,
  cost   TEXT,
  opened TEXT,
  closed TEXT
);

INSERT INTO people VALUES
  (1, 'Ana Patel', 'IT', 'ana.patel@example.com'),
  (2, 'Dev Sato', 'Sales', 'dev.sato@example.com'),
  (3, 'Grace Lopez', 'Support', 'grace.lopez@example.com'),
  (4, 'Priya Kim', 'Finance', 'priya.kim@example.com'),
  (5, 'Finn Berg', 'Finance', 'finn.berg@example.com'),
  (6, 'Ben Berg', 'IT', 'ben.berg@example.com'),
  (7, 'Jonas Okafor', 'Finance', 'jonas.okafor@example.com'),
  (8, 'Liam Novak', 'Finance', 'liam.novak@example.com'),
  (9, 'Iris Novak', 'Support', 'iris.novak@example.com'),
  (10, 'Chloe Lopez', 'Support', 'chloe.lopez@example.com'),
  (11, 'Elif Yilmaz', 'Finance', 'elif.yilmaz@example.com'),
  (12, 'Omar Sato', 'Finance', 'omar.sato@example.com');

INSERT INTO computers VALUES
  (1, 'PC-101', 'Windows 11', 60, 5),
  (2, 'PC-102', 'Windows 11', 60, NULL),
  (3, 'PC-103', 'Ubuntu 24.04', 240, 3),
  (4, 'PC-104', 'Ubuntu 24.04', 60, 2),
  (5, 'PC-105', 'Ubuntu 24.04', 12, 8),
  (6, 'PC-106', 'Ubuntu 24.04', 60, 10),
  (7, 'PC-107', 'Windows 10', 120, 7),
  (8, 'PC-108', 'Windows 11', 12, NULL),
  (9, 'PC-109', 'Ubuntu 24.04', 17, 1),
  (10, 'PC-110', 'Windows 10', 120, 11),
  (11, 'PC-111', 'Windows 10', 120, 9),
  (12, 'PC-112', 'Ubuntu 24.04', 20, NULL),
  (13, 'PC-113', 'Windows 10', 20, 5);

INSERT INTO tickets VALUES
  (1, 13, 'password', 'medium', 0.5, '2026-11-02 13:30'),
  (2, 11, 'network', 'medium', 1.5, '2026-11-02 16:30'),
  (3, 4, 'software', 'medium', 1.0, '2026-11-02 19:00'),
  (4, 5, 'malware', 'medium', 1.0, '2026-11-03 00:00'),
  (5, 13, 'network', 'high', 0.5, '2026-11-03 06:00'),
  (6, 11, 'network', 'medium', 3.0, '2026-11-03 08:00'),
  (7, 5, 'network', 'medium', 1.5, '2026-11-03 16:30'),
  (8, 5, 'password', 'high', 0.5, '2026-11-03 21:30'),
  (9, 2, 'software', 'medium', 0.5, '2026-11-04 03:30'),
  (10, 3, 'printer', 'medium', 2.0, '2026-11-04 11:30'),
  (11, 13, 'password', 'medium', 3.0, '2026-11-04 20:00'),
  (12, 6, 'software', 'medium', 0.5, '2026-11-05 05:30'),
  (13, 5, 'software', 'medium', 1.0, '2026-11-05 07:30'),
  (14, 6, 'password', 'medium', 3.0, '2026-11-05 16:30'),
  (15, 2, 'malware', 'medium', 1.0, '2026-11-06 04:30'),
  (16, 2, 'password', 'low', 3.0, '2026-11-06 14:00'),
  (17, 9, 'network', 'medium', 0.5, '2026-11-07 01:30'),
  (18, 6, 'password', 'medium', 4.5, '2026-11-07 16:30'),
  (19, 13, 'network', 'medium', 0.5, '2026-11-08 03:30'),
  (20, 13, 'malware', 'medium', 3.0, '2026-11-08 05:30'),
  (21, 2, 'password', 'medium', 0.5, '2026-11-08 08:30'),
  (22, 10, 'network', 'medium', 3.0, '2026-11-08 17:30'),
  (23, 13, 'password', 'high', 3.0, '2026-11-08 21:30'),
  (24, 11, 'password', 'high', 0.5, '2026-11-09 12:30'),
  (25, 6, 'password', 'medium', 4.5, '2026-11-09 21:00'),
  (26, 13, 'malware', 'medium', 1.5, '2026-11-10 11:30'),
  (27, 5, 'network', 'medium', 0.5, '2026-11-10 15:00'),
  (28, 6, 'software', 'medium', 0.5, '2026-11-11 00:00'),
  (29, 5, 'network', 'medium', 3.0, '2026-11-11 11:00'),
  (30, 3, 'network', 'medium', 0.5, '2026-11-11 18:30');

INSERT INTO old_tickets VALUES
  (1, 'it  ', 'chloe.lopez@Example.org', 'Cannot reach the wifi', '12', '$980.50', '2026-09-28 23:30', '2026-10-04 17:00'),
  (2, ' sales', 'omar.sato@example.com', 'PASSWORD reset', '10', '$980.00', '2026-09-02 15:00', '2026-09-03 03:30'),
  (3, '  sales ', 'grace.lopez@example.com', 'Password expired again', '9', '$120.50', '2026-09-04 16:00', '2026-09-06 00:00'),
  (4, 'Support  ', 'priya.kim@example.org', 'Cannot reach the wifi', '9', '$2,400.99', '2026-09-16 09:00', '2026-09-19 22:30'),
  (5, 'Finance  ', 'ben.berg@example.org', 'Cannot reach the wifi', '24', '$75.99', '2026-09-25 11:00', '2026-09-29 02:30'),
  (6, 'Sales  ', 'finn.berg@example.org', 'Forgot password', '12', '$40.00', '2026-09-27 10:30', '2026-10-01 12:30'),
  (7, ' it', 'finn.berg@example.net', 'Printer jam on floor 2', '1', '$75.99', '2026-09-14 01:00', '2026-09-15 18:30'),
  (8, '  support ', 'elif.yilmaz@example.com', 'Password expired again', '0.5', '$40.99', '2026-09-29 11:30', '2026-09-29 19:00'),
  (9, 'Support  ', 'grace.lopez@Example.org', 'Forgot password', '10', '$120.99', '2026-09-21 21:00', '2026-09-25 14:00'),
  (10, '  finance ', 'finn.berg@example.com', 'New laptop', '24', '$75.50', '2026-09-18 11:00', '2026-09-20 16:30'),
  (11, 'finance  ', 'finn.berg@example.com', 'Password expired again', '9', '$40.50', '2026-09-22 11:30', '2026-09-24 02:30'),
  (12, 'SUPPORT  ', 'liam.novak@example.com', 'New laptop', '1', '$15.00', '2026-09-09 13:30', '2026-09-11 06:00'),
  (13, '  Sales ', 'liam.novak@example.net', 'PASSWORD reset', '0.5', '$40.50', '2026-09-25 20:30', '2026-09-28 21:30'),
  (14, '  Finance ', 'ben.berg@Example.org', 'New laptop', '24', '$2,400.99', '2026-09-01 17:00', '2026-09-07 23:00'),
  (15, ' FINANCE', 'jonas.okafor@example.org', 'Password expired again', '0.5', '$40.50', '2026-09-19 02:00', '2026-09-24 18:00');
