-- Create the database for the library management system
-- This part is safe to run; it won't do anything if the database already exists.
CREATE DATABASE IF NOT EXISTS library_db;

-- Use the newly created database
USE library_db;

-- -----------------------------------------------------
-- Table `books`
-- The 'IF NOT EXISTS' clause prevents errors if the table is already there.
-- This section creates your database structure and is safe to run.
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS books (
  book_id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  author VARCHAR(255) NOT NULL,
  genre VARCHAR(100),
  publication_year INT,
  quantity INT NOT NULL CHECK (quantity >= 0),
  INDEX idx_title (title),
  INDEX idx_author (author)
);

-- -----------------------------------------------------
-- Table `members`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS members (
  member_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL,
  phone VARCHAR(20)
);

-- -----------------------------------------------------
-- Table `loans`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS loans (
  loan_id INT AUTO_INCREMENT PRIMARY KEY,
  book_id INT NOT NULL,
  member_id INT NOT NULL,
  loan_date DATE NOT NULL,
  due_date DATE NOT NULL,
  return_date DATE, -- NULL if the book has not been returned yet
  FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE,
  FOREIGN KEY (member_id) REFERENCES members(member_id) ON DELETE CASCADE
);


-- --------------------------------------------------------------------
-- DANGER ZONE: DO NOT RUN THE CODE BELOW UNLESS YOU WANT TO RESET ALL YOUR DATA
-- The following commands will DELETE your existing tables and data and
-- replace them with the original sample data. They are "commented out"
-- with /* ... */ so they will not run by default.
-- --------------------------------------------------------------------

/* -- UNCOMMENT THE SECTION BELOW TO PERFORM A FULL DATABASE RESET

-- Drop existing tables to start fresh
DROP TABLE IF EXISTS loans;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS members;

-- Re-run the CREATE TABLE statements above to rebuild the structure.


-- Insert Sample Data
-- Sample Books
INSERT INTO books (title, author, genre, publication_year, quantity) VALUES
('The Great Gatsby', 'F. Scott Fitzgerald', 'Fiction', 1925, 5),
('1984', 'George Orwell', 'Dystopian', 1949, 3),
('To Kill a Mockingbird', 'Harper Lee', 'Fiction', 1960, 7),
('The Catcher in the Rye', 'J.D. Salinger', 'Fiction', 1951, 4),
('A Brief History of Time', 'Stephen Hawking', 'Science', 1988, 2),
('Dune', 'Frank Herbert', 'Sci-Fi', 1965, 8),
('Pride and Prejudice', 'Jane Austen', 'Romance', 1813, 6),
('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 1937, 10),
('Sapiens: A Brief History of Humankind', 'Yuval Noah Harari', 'Non-Fiction', 2011, 5);

-- Sample Members
INSERT INTO members (name, email, phone) VALUES
('Alice Johnson', 'alice.j@email.com', '123-456-7890'),
('Bob Smith', 'bob.s@email.com', '234-567-8901'),
('Charlie Brown', 'charlie.b@email.com', '345-678-9012'),
('Diana Prince', 'diana.p@email.com', '456-789-0123'),
('Eve Polastri', 'eve.p@email.com', '567-890-1234');

-- Sample Loans
INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES
(2, 1, '2024-07-15', '2024-07-29');
UPDATE books SET quantity = quantity - 1 WHERE book_id = 2;

INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES
(3, 2, '2024-07-20', '2024-08-03');
UPDATE books SET quantity = quantity - 1 WHERE book_id = 3;

INSERT INTO loans (book_id, member_id, loan_date, due_date, return_date) VALUES
(1, 1, '2024-06-01', '2024-06-15', '2024-06-14');

INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES
(6, 3, '2024-07-22', '2024-08-05');
UPDATE books SET quantity = quantity - 1 WHERE book_id = 6;

INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES
(9, 4, '2024-07-25', '2024-08-08');
UPDATE books SET quantity = quantity - 1 WHERE book_id = 9;

*/

-- -----------------------------------------------------
-- You can run these SELECT statements to check your data
-- -----------------------------------------------------
SELECT * FROM books;
SELECT * FROM members;
SELECT * FROM loans;
