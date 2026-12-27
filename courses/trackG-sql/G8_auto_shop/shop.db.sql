-- Practice data (made up). You don't need to change this file: every query starts from a fresh copy of it.
CREATE TABLE customers (
  id   INTEGER PRIMARY KEY,
  name TEXT
);
CREATE TABLE cars (
  id          INTEGER PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(id),
  plate       TEXT,
  make        TEXT
);
CREATE TABLE mechanics (
  id          INTEGER PRIMARY KEY,
  name        TEXT,
  hourly_cost REAL                               -- what one hour of this mechanic's work costs the shop
);
CREATE TABLE jobs (
  id          INTEGER PRIMARY KEY,
  car_id      INTEGER REFERENCES cars(id),
  mechanic_id INTEGER REFERENCES mechanics(id),
  kind        TEXT,
  dropped_off TEXT,
  picked_up   TEXT,                              -- NULL: the car is still in the shop
  hours       REAL,                              -- hours of work
  price       REAL,                              -- what the customer is charged
  paid_on     TEXT                               -- NULL: not paid yet
);
CREATE TABLE parts (
  id     INTEGER PRIMARY KEY,
  job_id INTEGER REFERENCES jobs(id),            -- a job can use several parts, or none
  name   TEXT,
  cost   REAL
);

INSERT INTO customers VALUES
  (1, 'Iris Okafor'),
  (2, 'Jonas Novak'),
  (3, 'Ana Weber'),
  (4, 'Finn Berg'),
  (5, 'Dev Lopez'),
  (6, 'Hugo Kim'),
  (7, 'Chloe Kim'),
  (8, 'Ben Silva'),
  (9, 'Noor Kim');

INSERT INTO cars VALUES
  (1, 1, 'DL-546', 'Volvo'),
  (2, 2, 'HS-352', 'Fiat'),
  (3, 3, 'HR-422', 'Ford'),
  (4, 4, 'CN-833', 'Fiat'),
  (5, 5, 'GK-271', 'Fiat'),
  (6, 6, 'BN-827', 'Fiat'),
  (7, 7, 'GR-578', 'Ford'),
  (8, 8, 'EN-827', 'Fiat'),
  (9, 9, 'AM-484', 'Ford'),
  (10, 4, 'FM-582', 'Fiat'),
  (11, 1, 'GT-471', 'Toyota'),
  (12, 7, 'BP-797', 'Toyota');

INSERT INTO mechanics VALUES
  (1, 'Priya Walsh', 28.0),
  (2, 'Finn Kim', 32.0),
  (3, 'Liam Novak', 35.0),
  (4, 'Hugo Weber', 41.0);

INSERT INTO jobs VALUES
  (1, 3, 2, 'brakes', '2026-11-02 13:30', '2026-11-03 12:00', 3.0, 365.0, '2026-11-03'),
  (2, 11, 1, 'tires', '2026-11-02 17:30', '2026-11-03 16:00', 2.0, 464.0, '2026-11-03'),
  (3, 11, 4, 'inspection', '2026-11-03 04:00', '2026-11-03 10:30', 1.0, 78.0, '2026-11-03'),
  (4, 9, 3, 'engine', '2026-11-03 11:30', '2026-11-04 20:30', 9.0, 905.0, '2026-11-04'),
  (5, 11, 1, 'oil change', '2026-11-03 12:30', '2026-11-03 19:30', 1.5, 91.0, '2026-11-03'),
  (6, 11, 4, 'brakes', '2026-11-03 17:30', '2026-11-04 14:30', 3.0, 320.0, '2026-11-04'),
  (7, 12, 4, 'tires', '2026-11-03 22:00', '2026-11-04 18:30', 4.0, 446.0, NULL),
  (8, 3, 2, 'inspection', '2026-11-04 09:00', '2026-11-04 14:00', 1.0, 61.0, '2026-11-04'),
  (9, 12, 1, 'engine', '2026-11-04 21:00', '2026-11-05 16:30', 9.0, 909.0, '2026-11-05'),
  (10, 2, 3, 'oil change', '2026-11-05 06:30', '2026-11-05 23:00', 1.5, 114.0, '2026-11-05'),
  (11, 8, 1, 'engine', '2026-11-05 17:00', '2026-11-06 21:30', 9.0, 894.0, '2026-11-06'),
  (12, 1, 1, 'engine', '2026-11-06 02:30', '2026-11-07 16:30', 10.5, 904.0, '2026-11-07'),
  (13, 10, 2, 'tires', '2026-11-06 06:00', '2026-11-06 21:00', 2.5, 438.0, '2026-11-06'),
  (14, 4, 4, 'tires', '2026-11-06 14:00', '2026-11-07 09:00', 4.0, 437.0, '2026-11-07'),
  (15, 11, 1, 'tires', '2026-11-06 22:30', '2026-11-08 08:30', 4.0, 437.0, '2026-11-08'),
  (16, 6, 1, 'tires', '2026-11-07 04:00', '2026-11-08 02:30', 1.5, 477.0, '2026-11-08'),
  (17, 7, 2, 'inspection', '2026-11-07 06:30', '2026-11-07 21:30', 1.5, 72.0, '2026-11-07'),
  (18, 8, 4, 'brakes', '2026-11-07 15:00', '2026-11-08 21:00', 5.5, 320.0, NULL),
  (19, 10, 2, 'engine', '2026-11-07 23:00', '2026-11-08 11:30', 10.5, 915.0, '2026-11-08'),
  (20, 7, 2, 'inspection', '2026-11-08 01:30', '2026-11-08 15:00', 3.5, 42.0, NULL),
  (21, 2, 2, 'brakes', '2026-11-08 13:30', '2026-11-09 10:00', 3.5, 335.0, '2026-11-09'),
  (22, 9, 4, 'oil change', '2026-11-08 15:30', '2026-11-09 12:00', 0.5, 105.0, '2026-11-09'),
  (23, 9, 3, 'oil change', '2026-11-08 18:00', '2026-11-09 22:00', 3.0, 107.0, '2026-11-09'),
  (24, 2, 3, 'inspection', '2026-11-09 01:00', '2026-11-09 18:30', 1.0, 93.0, '2026-11-09'),
  (25, 4, 4, 'engine', '2026-11-09 12:00', '2026-11-10 15:00', 10.5, 909.0, '2026-11-10'),
  (26, 10, 1, 'inspection', '2026-11-09 20:30', '2026-11-10 12:30', 1.5, 81.0, '2026-11-10'),
  (27, 5, 3, 'oil change', '2026-11-10 06:00', NULL, 1.0, 105.0, NULL),
  (28, 9, 1, 'inspection', '2026-11-10 15:00', NULL, 1.0, 53.0, NULL),
  (29, 2, 3, 'inspection', '2026-11-11 02:00', '2026-11-11 13:00', 1.0, 88.0, '2026-11-11'),
  (30, 6, 3, 'inspection', '2026-11-11 04:00', NULL, 3.5, 45.0, NULL);

INSERT INTO parts VALUES
  (1, 1, 'brake pads', 85.0),
  (2, 1, 'brake discs', 125.0),
  (3, 2, 'tire', 83.0),
  (4, 4, 'gasket', 60.0),
  (5, 4, 'timing belt', 149.0),
  (6, 4, 'water pump', 92.0),
  (7, 5, 'oil', 26.0),
  (8, 5, 'oil filter', 16.0),
  (9, 6, 'brake pads', 93.0),
  (10, 6, 'brake discs', 117.0),
  (11, 7, 'tire', 75.0),
  (12, 7, 'tire', 80.0),
  (13, 7, 'tire', 80.0),
  (14, 7, 'tire', 85.0),
  (15, 9, 'gasket', 60.0),
  (16, 9, 'timing belt', 145.0),
  (17, 9, 'water pump', 102.0),
  (18, 10, 'oil', 31.0),
  (19, 10, 'oil filter', 17.0),
  (20, 11, 'gasket', 57.0),
  (21, 12, 'gasket', 60.0),
  (22, 12, 'timing belt', 141.0),
  (23, 12, 'water pump', 101.0),
  (24, 13, 'tire', 86.0),
  (25, 13, 'tire', 75.0),
  (26, 14, 'tire', 76.0),
  (27, 14, 'tire', 87.0),
  (28, 14, 'tire', 76.0),
  (29, 14, 'tire', 86.0),
  (30, 15, 'tire', 77.0),
  (31, 16, 'tire', 84.0),
  (32, 16, 'tire', 85.0),
  (33, 18, 'brake pads', 86.0),
  (34, 18, 'brake discs', 119.0),
  (35, 19, 'gasket', 62.0),
  (36, 19, 'timing belt', 140.0),
  (37, 19, 'water pump', 101.0),
  (38, 21, 'brake pads', 93.0),
  (39, 21, 'brake discs', 117.0),
  (40, 22, 'oil', 20.0),
  (41, 22, 'oil filter', 5.0),
  (42, 23, 'oil', 27.0),
  (43, 25, 'gasket', 59.0),
  (44, 25, 'timing belt', 140.0),
  (45, 27, 'oil', 26.0),
  (46, 27, 'oil filter', 11.0);
