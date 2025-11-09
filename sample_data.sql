-- ============================
-- Create Students Table
-- ============================
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    grade VARCHAR(5) NOT NULL
);

-- ============================
-- Create Assignments Table
-- ============================
CREATE TABLE IF NOT EXISTS assignments (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    score INT NOT NULL
);


INSERT INTO students (id, name, grade) VALUES
(1, 'Amy Johnson', 'A'),
(2, 'John Parker', 'B'),
(3, 'Emily Stone', 'A');

INSERT INTO assignments (id, title, score) VALUES
(1, 'Math Test – Algebra', 88),
(2, 'Science Quiz – Chemistry', 92),
(3, 'History Essay – WW2', 85);
