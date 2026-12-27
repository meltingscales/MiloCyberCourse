-- Practice data (made up). You don't need to change this file: every query starts from a fresh copy of it.
CREATE TABLE members (
  id     INTEGER PRIMARY KEY,
  name   TEXT,
  city   TEXT,
  joined TEXT
);
CREATE TABLE books (
  id    INTEGER PRIMARY KEY,
  title TEXT,
  genre TEXT,
  pages INTEGER
);
CREATE TABLE loans (
  id        INTEGER PRIMARY KEY,
  book_id   INTEGER REFERENCES books(id),
  member_id INTEGER REFERENCES members(id),
  borrowed  TEXT,
  returned  TEXT                                 -- NULL: not back yet
);
-- Copied from an old spreadsheet: every column except id is text, and it is messy.
CREATE TABLE old_fines (
  id     INTEGER PRIMARY KEY,
  member TEXT,
  amount TEXT,
  note   TEXT
);

INSERT INTO members VALUES
  (1, 'Omar Sato', 'Redhill', '2024-05-22'),
  (2, 'Elif Berg', 'Milltown', '2026-03-10'),
  (3, 'Dev Kim', 'Redhill', '2026-04-27'),
  (4, 'Hugo Yilmaz', 'Redhill', '2026-03-16'),
  (5, 'Grace Yilmaz', 'Redhill', '2025-03-26'),
  (6, 'Maya Silva', 'Redhill', '2026-02-25'),
  (7, 'Finn Okafor', 'Oakford', '2024-01-08'),
  (8, 'Ana Patel', 'Lakeside', '2024-01-18'),
  (9, 'Ben Berg', 'Lakeside', '2026-05-25'),
  (10, 'Jonas Sato', 'Redhill', '2025-03-05'),
  (11, 'Chloe Okafor', 'Redhill', '2026-03-25'),
  (12, 'Kira Walsh', 'Milltown', '2024-05-12'),
  (13, 'Priya Walsh', 'Redhill', '2024-05-19'),
  (14, 'Iris Kim', 'Milltown', '2026-02-22');

INSERT INTO books VALUES
  (1, 'The Golden Harbor', 'fantasy', 170),
  (2, 'The Broken Code', 'fantasy', 260),
  (3, 'The Broken Winter', 'fantasy', 240),
  (4, 'The Glass Key', 'history', 350),
  (5, 'The Last Garden', 'crime', 220),
  (6, 'The Glass Code', 'crime', 310),
  (7, 'The Silent Code', 'science', 250),
  (8, 'The Golden Winter', 'crime', 260),
  (9, 'The Last Key', 'crime', 640),
  (10, 'The Glass Harbor', 'history', 560),
  (11, 'The Glass Garden', 'crime', 420),
  (12, 'The Last Code', 'travel', 400),
  (13, 'The Golden Garden', 'crime', 540),
  (14, 'The Silent Garden', 'crime', 260),
  (15, 'The Silent Harbor', 'science', 610),
  (16, 'The Golden Key', 'crime', 300),
  (17, 'The Last Harbor', 'science', 130),
  (18, 'The Golden Code', 'fantasy', 130);

INSERT INTO loans VALUES
  (1, 11, 8, '2026-07-01', '2026-08-03'),
  (2, 16, 3, '2026-07-07', '2026-08-11'),
  (3, 13, 2, '2026-07-09', '2026-07-20'),
  (4, 17, 6, '2026-07-12', '2026-08-02'),
  (5, 9, 11, '2026-07-18', '2026-08-19'),
  (6, 17, 13, '2026-07-23', '2026-08-07'),
  (7, 12, 9, '2026-07-25', '2026-08-31'),
  (8, 4, 9, '2026-07-27', '2026-09-10'),
  (9, 13, 2, '2026-08-02', '2026-08-22'),
  (10, 10, 11, '2026-08-05', '2026-08-31'),
  (11, 12, 6, '2026-08-09', '2026-08-22'),
  (12, 6, 13, '2026-08-11', '2026-09-09'),
  (13, 10, 6, '2026-08-17', '2026-09-27'),
  (14, 10, 13, '2026-08-21', '2026-09-19'),
  (15, 14, 6, '2026-08-24', '2026-08-31'),
  (16, 12, 9, '2026-08-26', '2026-09-30'),
  (17, 16, 11, '2026-08-28', '2026-09-19'),
  (18, 5, 6, '2026-09-02', '2026-10-05'),
  (19, 17, 6, '2026-09-06', '2026-09-14'),
  (20, 6, 7, '2026-09-06', '2026-10-15'),
  (21, 17, 9, '2026-09-09', '2026-09-28'),
  (22, 16, 14, '2026-09-10', '2026-10-13'),
  (23, 10, 8, '2026-09-15', '2026-10-18'),
  (24, 11, 10, '2026-09-17', '2026-09-30'),
  (25, 8, 7, '2026-09-19', '2026-09-25'),
  (26, 14, 11, '2026-09-23', '2026-10-02'),
  (27, 11, 7, '2026-09-25', '2026-11-02'),
  (28, 1, 1, '2026-09-25', '2026-10-29'),
  (29, 17, 1, '2026-09-25', '2026-10-22'),
  (30, 11, 1, '2026-09-29', '2026-10-04'),
  (31, 8, 10, '2026-10-04', '2026-11-17'),
  (32, 8, 2, '2026-10-07', '2026-10-30'),
  (33, 6, 3, '2026-10-12', '2026-11-03'),
  (34, 13, 1, '2026-10-15', '2026-11-13'),
  (35, 17, 9, '2026-10-20', '2026-11-25'),
  (36, 1, 9, '2026-10-22', NULL),
  (37, 9, 13, '2026-10-24', NULL),
  (38, 4, 10, '2026-10-30', NULL),
  (39, 6, 10, '2026-10-31', NULL),
  (40, 16, 10, '2026-11-01', NULL);

INSERT INTO old_fines VALUES
  (1, 'HUGO YILMAZ', '$2.50', 'Book lost'),
  (2, 'HUGO YILMAZ', '$1,400.00', 'damaged cover'),
  (3, 'hugo yilmaz', '$35.00', 'Book lost'),
  (4, 'hugo yilmaz  ', '$1,400.00', 'Late again'),
  (5, ' OMAR SATO', '$7.50', 'lost in the mail'),
  (6, ' Dev Kim', '$7.50', 'damaged cover'),
  (7, ' HUGO YILMAZ', '$60.00', 'Book lost'),
  (8, 'MAYA SILVA', '$12.00', 'Book lost'),
  (9, 'grace yilmaz', '$2.50', 'lost in the mail'),
  (10, 'Omar Sato', '$7.50', 'LOST book'),
  (11, 'HUGO YILMAZ  ', '$1,150.00', 'Book lost'),
  (12, 'elif berg  ', '$35.00', 'Late again'),
  (13, ' grace yilmaz', '$1,150.00', 'returned late'),
  (14, 'Grace Yilmaz  ', '$2.50', 'lost in the mail'),
  (15, 'Dev Kim', '$7.50', 'Book lost'),
  (16, 'grace yilmaz', '$7.50', 'damaged cover');
