# Python Object-Oriented Programming (OOP) Projects

Welcome to the **Python OOP Projects** repository! This collection is designed to demonstrate core **Object-Oriented Programming (OOP)** concepts through practical, real-world mini-projects implemented in Python.

---

## 💡 What is OOP in Python?

**Object-Oriented Programming (OOP)** is a programming paradigm based on the concept of "objects", which can contain data (attributes) and code (methods). Python natively supports OOP, allowing you to structure code to be modular, reusable, and easy to maintain.

### Core Concepts Covered:

1. **Classes and Objects:**
   * **Class:** A blueprint/template for creating objects (e.g., a `BankAccount` or `Employee` template).
   * **Object:** An instance of a class with specific values (e.g., a specific user's bank account).

2. **Encapsulation:**
   * Restricting direct access to an object's internal state and wrapping data with methods. In Python, private/protected variables are denoted using single (`_`) or double (`__`) underscores.

3. **Inheritance:**
   * Allowing a child class to inherit attributes and methods from a parent class, promoting code reuse (e.g., a `Doctor` class inheriting from a base `Person` class).

4. **Polymorphism:**
   * The ability of different classes to respond to the same method call in their own specific way (e.g., method overriding).

5. **Abstraction:**
   * Hiding complex implementation details and showing only necessary features to the user (often implemented using Python's `abc` module).

---

## 📁 Repository Structure & Project Descriptions

This repository contains four mini-projects, each focusing on practical OOP design:

### 1. 🏦 Bank Account System (`/Bank-Account`)
* **Overview:** A simulation of fundamental banking operations.
* **Key OOP Features:** Demonstrates **Encapsulation** by protecting account balances and sensitive data, along with methods for deposits, withdrawals, and balance inquiries.

### 2. 👨‍💼 Employee Record Management System (`/Employee-Record-Management-System`)
* **Overview:** A management system for handling employee records, tracking salaries, designations, and departmental details.
* **Key OOP Features:** Utilizes **Inheritance** (e.g., differentiating between Full-time, Part-time, or Managerial staff) and **Encapsulation** for sensitive HR data.

### 3. 🏥 Hospital Management System (`/Hospital-Management-System`)
* **Overview:** An application to manage patients, doctors, medical appointments, and prescriptions within a hospital environment.
* **Key OOP Features:** Highlights relationship modeling (**Association / Composition**), where classes like `Doctor`, `Patient`, and `Appointment` interact with each other seamlessly.

### 4. 📚 Library Management System (`/Library-Management-System`)
* **Overview:** A system designed to manage library inventories, track available books, and handle book borrowing and returning for members.
* **Key OOP Features:** Demonstrates **Abstraction** and **Polymorphism** for issuing/returning different media types and maintaining member records.

---

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Parimal-Mishra/Python-OOP-Projects.git](https://github.com/Parimal-Mishra/Python-OOP-Projects.git)
   cd Python-OOP-Projects
