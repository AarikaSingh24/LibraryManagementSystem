# Library Management System

A comprehensive library management system built with Python and MySQL, featuring a modern GUI interface for managing books, members, and loans.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Database Schema](#database-schema)
- [Installation & Setup](#installation--setup)
- [Usage Guide](#usage-guide)
- [Technical Details](#technical-details)
- [File Structure](#file-structure)
- [Dependencies](#dependencies)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

This Library Management System is a full-featured desktop application designed to streamline library operations. It provides an intuitive graphical user interface for managing books, library members, and loan transactions. The system is built using Python with Tkinter for the GUI and MySQL for data persistence.

### Key Capabilities
- **Book Management**: Add, edit, delete, and search books
- **Member Management**: Register and manage library members
- **Loan Management**: Issue books, track returns, and calculate fines
- **Dashboard**: Real-time statistics and overview
- **Search Functionality**: Find books by title or author
- **Fine Calculation**: Automatic overdue fine calculation

## ✨ Features

### 📚 Book Management
- **Add New Books**: Complete book information including title, author, genre, publication year, and quantity
- **Edit Books**: Modify existing book details
- **Delete Books**: Remove books from the library (with confirmation)
- **Search Books**: Find books by title or author using partial matching
- **Inventory Tracking**: Real-time quantity management

### 👥 Member Management
- **Register Members**: Add new library members with contact information
- **Edit Member Details**: Update member information
- **Delete Members**: Remove members (prevents deletion if they have active loans)
- **Contact Information**: Store name, email, and phone number

### 📖 Loan Management
- **Issue Books**: Loan books to members with automatic due date calculation (14 days)
- **Return Books**: Process book returns with fine calculation
- **Overdue Tracking**: View overdue books with calculated fines
- **Fine System**: Automatic calculation of overdue fines (₹1 per day)
- **Loan History**: Track all loan transactions

### 📊 Dashboard
- **Real-time Statistics**: 
  - Total books in inventory
  - Unique book titles
  - Total registered members
  - Books currently on loan
- **Refresh Capability**: Update statistics on demand

### 🎨 User Interface
- **Modern Design**: Clean, professional interface using ttkthemes
- **Tabbed Interface**: Organized sections for different functions
- **Responsive Layout**: Adapts to different window sizes
- **Status Bar**: Real-time status updates
- **Confirmation Dialogs**: Prevents accidental deletions

## 🏗️ System Architecture

The system follows a three-tier architecture:

1. **Presentation Layer**: Tkinter GUI with themed styling
2. **Business Logic Layer**: Python application logic
3. **Data Layer**: MySQL database with relational schema

### Technology Stack
- **Frontend**: Tkinter (Python's standard GUI library)
- **Theming**: ttkthemes for modern appearance
- **Backend**: Python 3.x
- **Database**: MySQL 8.0+
- **Database Connector**: mysql-connector-python

## 🗄️ Database Schema

### Database: `library_db`

#### Table: `books`
Stores comprehensive book information with indexing for performance.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `book_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique book identifier |
| `title` | VARCHAR(255) | NOT NULL, INDEX | Book title |
| `author` | VARCHAR(255) | NOT NULL, INDEX | Book author |
| `genre` | VARCHAR(100) | NULL | Book genre/category |
| `publication_year` | INT | NULL | Year of publication |
| `quantity` | INT | NOT NULL, CHECK (>= 0) | Available copies |

#### Table: `members`
Stores library member information with unique email constraint.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `member_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique member identifier |
| `name` | VARCHAR(255) | NOT NULL | Member's full name |
| `email` | VARCHAR(255) | UNIQUE, NOT NULL | Member's email address |
| `phone` | VARCHAR(20) | NULL | Member's phone number |

#### Table: `loans`
Tracks all book loan transactions with foreign key relationships.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `loan_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique loan identifier |
| `book_id` | INT | NOT NULL, FOREIGN KEY | Reference to books table |
| `member_id` | INT | NOT NULL, FOREIGN KEY | Reference to members table |
| `loan_date` | DATE | NOT NULL | Date book was issued |
| `due_date` | DATE | NOT NULL | Date book is due (14 days from loan) |
| `return_date` | DATE | NULL | Date book was returned (NULL if not returned) |

### Relationships
- `loans.book_id` → `books.book_id` (CASCADE DELETE)
- `loans.member_id` → `members.member_id` (CASCADE DELETE)

### Sample Data
The database includes sample data for testing:
- **9 Sample Books**: Classic literature and modern titles
- **5 Sample Members**: Test user accounts
- **5 Sample Loans**: Various loan scenarios including overdue books

## 🚀 Installation & Setup

### Prerequisites
1. **Python 3.7+** installed on your system
2. **MySQL Server 8.0+** running locally or remotely
3. **MySQL Connector for Python**

### Step 1: Database Setup
1. Start your MySQL server
2. Open MySQL command line or workbench
3. Execute the `library_db.sql` file:
   ```sql
   source /path/to/library_db.sql;
   ```
   Or copy and paste the contents directly into your MySQL client.

### Step 2: Python Dependencies
Install required Python packages:
```bash
pip install mysql-connector-python ttkthemes
```

### Step 3: Configuration
Edit the database connection settings in `library_management_python.py`:

```python
db_connection = create_connection(
    "localhost",      # Database host
    "root",          # MySQL username
    "123456",        # MySQL password
    "library_db"     # Database name
)
```

### Step 4: Run the Application
```bash
python library_management_python.py
```

## 📖 Usage Guide

### Getting Started
1. **Launch the Application**: Run the Python script
2. **Verify Connection**: Check the status bar for "Connected Successfully"
3. **Explore Dashboard**: View library statistics on the main tab

### Managing Books

#### Adding a New Book
1. Navigate to "Books Management" tab
2. Click "Add Book" button
3. Fill in the form:
   - **Title**: Book title (required)
   - **Author**: Book author (required)
   - **Genre**: Book category (optional)
   - **Publication Year**: Year published (optional)
   - **Quantity**: Number of copies (required)
4. Click "Submit"

#### Editing a Book
1. Select a book from the list (double-click or select and click "Edit Selected")
2. Modify the desired fields
3. Click "Submit"

#### Searching Books
1. Click "Search" button in Books Management
2. Enter title or author name (partial matches supported)
3. Results will display in the main list

### Managing Members

#### Adding a New Member
1. Navigate to "Members Management" tab
2. Click "Add Member" button
3. Fill in the form:
   - **Name**: Full name (required)
   - **Email**: Email address (required, must be unique)
   - **Phone**: Phone number (optional)
4. Click "Submit"

#### Editing a Member
1. Select a member from the list
2. Click "Edit Selected"
3. Modify the desired fields
4. Click "Submit"

### Managing Loans

#### Issuing a Book
1. Navigate to "Loans Management" tab
2. Click "Issue Book" button
3. Enter:
   - **Book ID**: ID of the book to loan
   - **Member ID**: ID of the member borrowing
4. Click "Submit"
   - System automatically sets due date to 14 days from today
   - Book quantity is decremented

#### Returning a Book
1. Click "Return Book" button
2. Enter the **Loan ID** of the loan to return
3. Click "Submit"
   - If overdue, fine will be calculated and displayed
   - Book quantity is incremented
   - Return date is recorded

#### Viewing Overdue Books
1. Click "Show Overdue" button
2. View list of overdue books with calculated fines
3. Fine rate: ₹1 per day overdue

## 🔧 Technical Details

### Database Operations
- **Connection Management**: Automatic connection handling with error recovery
- **Transaction Safety**: Rollback on errors, commit on success
- **Query Optimization**: Indexed columns for faster searches
- **Data Integrity**: Foreign key constraints and check constraints

### GUI Features
- **Responsive Design**: Adapts to window resizing
- **Modal Dialogs**: Form windows prevent interaction with main window
- **Error Handling**: User-friendly error messages
- **Status Updates**: Real-time status bar updates

### Fine Calculation
- **Rate**: ₹1 per day overdue
- **Calculation**: `(Current Date - Due Date) × Fine Rate`
- **Display**: Shows in loans list and return dialog

### Data Validation
- **Required Fields**: Title, Author, Name, Email
- **Numeric Validation**: Year, Quantity, IDs must be valid numbers
- **Email Uniqueness**: Prevents duplicate email addresses
- **Quantity Constraints**: Cannot go below 0

## 📁 File Structure

```
Lib/
├── library_db.sql                    # Database schema and sample data
├── library_management_python.py      # Main application file
└── README.md                         # This documentation file
```

### File Descriptions

#### `library_db.sql`
- Complete database schema definition
- Sample data for testing
- Indexes for performance optimization
- Foreign key relationships

#### `library_management_python.py`
- Main application class `LibraryApp`
- GUI implementation using Tkinter
- Database connection and query methods
- Form handling and validation
- Event handlers and callbacks

## 📦 Dependencies

### Required Python Packages
```txt
mysql-connector-python>=8.0.0
ttkthemes>=3.2.0
```

### System Requirements
- **Python**: 3.7 or higher
- **MySQL**: 8.0 or higher
- **RAM**: Minimum 512MB
- **Storage**: 100MB free space

## ⚙️ Configuration

### Database Configuration
Modify these settings in the main script:

```python
# Database connection parameters
HOST = "localhost"      # Database server address
USER = "root"          # Database username
PASSWORD = "123456"    # Database password
DATABASE = "library_db" # Database name
```

### Application Settings
```python
# GUI settings
WINDOW_SIZE = "1300x750"  # Main window dimensions
THEME = "arc"             # GUI theme
FINE_RATE = 1             # Fine per day (₹1)
LOAN_PERIOD = 14          # Days for loan period
```

### Fine System Configuration
- **Fine Rate**: ₹1 per day (configurable)
- **Loan Period**: 14 days (configurable)
- **Currency**: Indian Rupees (₹)

## 🔍 Troubleshooting

### Common Issues

#### Database Connection Errors
**Problem**: "Failed to connect to database"
**Solutions**:
1. Verify MySQL server is running
2. Check username and password
3. Ensure database exists
4. Verify host address and port

#### Import Errors
**Problem**: "No module named 'mysql.connector'"
**Solution**: Install the package:
```bash
pip install mysql-connector-python
```

#### GUI Display Issues
**Problem**: Unstyled or broken interface
**Solution**: Install ttkthemes:
```bash
pip install ttkthemes
```

#### Permission Errors
**Problem**: Cannot access database
**Solution**: Grant proper MySQL permissions:
```sql
GRANT ALL PRIVILEGES ON library_db.* TO 'username'@'localhost';
FLUSH PRIVILEGES;
```

### Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "Title and Author cannot be empty" | Missing required fields | Fill in all required fields |
| "Year and Quantity must be valid numbers" | Invalid numeric input | Enter valid numbers |
| "Book is not available" | No copies available | Check book quantity |
| "Cannot delete member" | Member has active loans | Return all books first |
| "Invalid Loan ID" | Non-existent loan | Check loan ID carefully |

### Performance Tips
1. **Regular Backups**: Backup database regularly
2. **Index Maintenance**: Monitor query performance
3. **Connection Pooling**: For high-traffic scenarios
4. **Data Archiving**: Archive old loan records periodically

## 🔮 Future Enhancements

### Planned Features
- **Barcode Integration**: Scan books and member cards
- **Email Notifications**: Automated overdue reminders
- **Reports Generation**: Export loan history and statistics
- **Multi-language Support**: Internationalization
- **Backup/Restore**: Built-in database backup functionality
- **User Authentication**: Login system for librarians
- **Advanced Search**: Filter by genre, year, availability
- **Reservation System**: Book reservation functionality

### Technical Improvements
- **API Integration**: RESTful API for web interface
- **Cloud Database**: Support for cloud database services
- **Mobile App**: Companion mobile application
- **Data Analytics**: Advanced reporting and analytics
- **Automated Testing**: Unit and integration tests

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📞 Support

For support and questions:
1. Check the troubleshooting section above
2. Review the error messages table
3. Verify your setup matches the requirements
4. Test with the provided sample data

---

**Note**: This system is designed for educational and small to medium library environments. For enterprise use, consider additional security measures and scalability features.
