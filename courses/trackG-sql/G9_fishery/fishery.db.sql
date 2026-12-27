-- Practice data (made up). You don't need to change this file: every query starts from a fresh copy of it.
CREATE TABLE boats (
  id     INTEGER PRIMARY KEY,
  name   TEXT,
  harbor TEXT
);
CREATE TABLE species (
  id       INTEGER PRIMARY KEY,
  name     TEXT,
  quota_kg INTEGER                               -- how much may be caught this year, by all boats together
);
CREATE TABLE trips (
  id       INTEGER PRIMARY KEY,
  boat_id  INTEGER REFERENCES boats(id),
  season   TEXT,
  departed TEXT,
  returned TEXT
);
-- What each trip reported: one row per species. A trip without rows here didn't send in its report.
CREATE TABLE catches (
  id         INTEGER PRIMARY KEY,
  trip_id    INTEGER REFERENCES trips(id),
  species_id INTEGER REFERENCES species(id),
  weight     TEXT                                -- typed in by hand, like '1,250 kg'
);

INSERT INTO boats VALUES
  (1, 'Marigold', 'Eastbay'),
  (2, 'Stormbird', 'Skerry'),
  (3, 'Northern Star', 'Northport'),
  (4, 'Pelican', 'Skerry'),
  (5, 'Old Tom', 'Eastbay'),
  (6, 'Sea Otter', 'Northport');

INSERT INTO species VALUES
  (1, 'cod', 24000),
  (2, 'haddock', 15000),
  (3, 'herring', 40000),
  (4, 'mackerel', 30000),
  (5, 'plaice', 9000),
  (6, 'sole', 6000);

INSERT INTO trips VALUES
  (1, 1, 'winter', '2026-01-02 05:00', '2026-01-04 04:00'),
  (2, 2, 'winter', '2026-01-06 05:00', '2026-01-07 15:00'),
  (3, 3, 'winter', '2026-01-10 06:00', '2026-01-11 21:00'),
  (4, 4, 'winter', '2026-01-14 03:00', '2026-01-15 17:00'),
  (5, 5, 'winter', '2026-01-18 08:00', '2026-01-18 19:30'),
  (6, 6, 'winter', '2026-01-22 05:00', '2026-01-23 14:30'),
  (7, 5, 'spring', '2026-04-02 06:00', '2026-04-03 21:30'),
  (8, 5, 'spring', '2026-04-06 08:00', '2026-04-06 21:00'),
  (9, 1, 'spring', '2026-04-10 03:00', '2026-04-11 12:00'),
  (10, 4, 'spring', '2026-04-14 03:00', '2026-04-14 16:00'),
  (11, 5, 'spring', '2026-04-18 08:00', '2026-04-18 17:30'),
  (12, 5, 'spring', '2026-04-22 03:00', '2026-04-23 14:00'),
  (13, 2, 'summer', '2026-07-02 03:00', '2026-07-03 15:30'),
  (14, 3, 'summer', '2026-07-06 04:00', '2026-07-07 10:00'),
  (15, 2, 'summer', '2026-07-10 05:00', '2026-07-10 16:00'),
  (16, 5, 'summer', '2026-07-14 04:00', '2026-07-15 15:30'),
  (17, 4, 'summer', '2026-07-18 07:00', '2026-07-19 14:30'),
  (18, 1, 'summer', '2026-07-22 04:00', '2026-07-23 21:30'),
  (19, 4, 'autumn', '2026-10-02 07:00', '2026-10-02 15:30'),
  (20, 3, 'autumn', '2026-10-06 05:00', '2026-10-07 01:30'),
  (21, 5, 'autumn', '2026-10-10 06:00', '2026-10-10 23:30'),
  (22, 4, 'autumn', '2026-10-14 05:00', '2026-10-15 03:30'),
  (23, 6, 'autumn', '2026-10-18 08:00', '2026-10-20 00:00'),
  (24, 3, 'autumn', '2026-10-22 05:00', '2026-10-22 16:30');

INSERT INTO catches VALUES
  (1, 1, 4, '1,290kg'),
  (2, 1, 5, '690 kg'),
  (3, 3, 2, '2,010 kg'),
  (4, 4, 1, '2,880kg'),
  (5, 4, 2, ' 1,680 kg'),
  (6, 4, 4, '3,430kg'),
  (7, 4, 6, ' 690 kg'),
  (8, 5, 1, '2,320 KG'),
  (9, 5, 2, '1,830 kg'),
  (10, 6, 5, ' 440 kg'),
  (11, 7, 2, '390 kg'),
  (12, 7, 4, '3,090 kg'),
  (13, 7, 5, '830 KG'),
  (14, 7, 6, '690kg'),
  (15, 8, 1, '2,400 kg'),
  (16, 8, 4, '1,820 KG'),
  (17, 8, 5, '740 KG'),
  (18, 8, 6, '560 KG'),
  (19, 9, 1, '3,060kg'),
  (20, 9, 4, '1,160kg'),
  (21, 9, 6, ' 330 kg'),
  (22, 10, 4, '1,780 kg'),
  (23, 10, 5, '670 kg'),
  (24, 10, 6, '230kg'),
  (25, 11, 1, '2,610 KG'),
  (26, 11, 5, ' 210 kg'),
  (27, 12, 2, '690 kg'),
  (28, 12, 4, '1,700 kg'),
  (29, 12, 5, '570 KG'),
  (30, 12, 6, '660 KG'),
  (31, 13, 5, '360kg'),
  (32, 14, 4, '1,800kg'),
  (33, 15, 1, '1,680 kg'),
  (34, 15, 2, '1,310 kg'),
  (35, 15, 4, '2,970 kg'),
  (36, 15, 5, '830kg'),
  (37, 16, 2, ' 2,020 kg'),
  (38, 16, 4, '2,940kg'),
  (39, 16, 6, '720 kg'),
  (40, 19, 1, '2,620 kg'),
  (41, 19, 4, '3,220 kg'),
  (42, 19, 6, '240 KG'),
  (43, 20, 1, '2,760 KG'),
  (44, 20, 4, '3,500 kg'),
  (45, 20, 5, '410 kg'),
  (46, 21, 2, '470kg'),
  (47, 22, 1, '700kg'),
  (48, 22, 4, ' 4,000 kg'),
  (49, 22, 5, ' 550 kg'),
  (50, 22, 6, '420 KG'),
  (51, 23, 1, '730 KG'),
  (52, 23, 2, '1,630 kg'),
  (53, 23, 5, '210 kg'),
  (54, 24, 4, '3,110 kg'),
  (55, 24, 6, ' 400 kg');
