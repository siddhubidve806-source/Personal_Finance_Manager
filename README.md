# Personal_Finance_Manager
A modular Python command-line application to track expenses, manage financial records, and generate spending reports using CSV-based data persistence and object-oriented design.

# 📊 Project Report
## Personal Finance Manager (Python CLI Application)

---

## 1. Project Overview
Personal Finance Manager is a command-line based Python application designed to help users track and manage their daily expenses. The system allows users to record expenses, store them persistently using CSV files, and generate financial reports to analyze spending behavior.

The application follows a modular architecture using object-oriented programming principles to ensure maintainability and scalability.

---

## 2. Project Objectives
The main objectives of this project are:

- To provide an easy way to record daily expenses.
- To store financial data permanently using files.
- To analyze spending patterns.
- To generate expense reports.
- To practice real-world Python project development.
- To implement modular and structured programming.

---

## 3. Key Characteristics
- Command-line interface for user interaction
- Modular code structure
- Object-oriented implementation
- CSV-based data storage
- Expense analytics and reporting
- Input validation and error handling
- Extensible project architecture

---

## 4. Technology Stack
The project is implemented using:

- Python 3
- CSV module for data persistence
- Command Line Interface (CLI)
- Standard Python libraries

No external libraries are required.

---

## 5. Project Structure

personal_finance_manager/
│
├── main.py # Application entry point
├── expense.py # Expense class definition
├── file_manager.py # CSV operations
├── menu.py # CLI menu handling
├── reports.py # Expense calculations
├── utils.py # Validation utilities
│
├── data/
│ └── expenses.csv # Expense storage file
│
└── reports/
└── project_report.md # Project documentation


---

## 6. System Features

### Expense Management
- Add new expenses
- View stored expenses
- Persistent data storage

### Reporting Features
- Total expense calculation
- Average expense calculation
- Category-wise spending analysis

### Validation Features
- Input validation for numeric values
- Prevention of empty inputs
- Error handling for incorrect data

### File Handling
- Automatic loading of expenses
- Automatic saving of records

---

## 7. Program Workflow
1. Program starts from `main.py`.
2. Expense data loads from CSV file.
3. Menu interface is displayed.
4. User selects an operation.
5. Data updates and saves automatically.
6. Reports are generated on request.

---

## 8. Learning Outcomes
This project helps understand:

- Object-Oriented Programming in Python
- Modular programming practices
- File handling with CSV
- CLI application design
- Real-world project structuring

---

## 9. Future Improvements
Possible upgrades include:

- Graphical User Interface (GUI)
- Database storage (SQLite/MySQL)
- Expense editing and deletion
- Monthly budgeting tools
- Data visualization charts
- Web-based finance manager

---

## 10. Conclusion
The Personal Finance Manager project demonstrates practical Python programming skills and provides a real-world application for managing personal finances. It serves as a strong portfolio project for academic and professional purposes.

---

