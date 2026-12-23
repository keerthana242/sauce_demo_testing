# sauce_demo_testing
# SauceDemo Test Automation

## Project Overview

This project automates the **Login and End-to-End Shopping functionalities** of the SauceDemo Web Application using **Python, Selenium WebDriver, Pytest, and Excel**.

The framework uses the **Page Object Model (POM)** design pattern to organize automation code and improve maintainability.

Excel is used for **data-driven testing**, allowing multiple login credentials and customer details to be tested automatically.

The project validates login functionality, product selection, cart management, checkout, order confirmation, and logout.

---

## Tools Used

- Python
- Selenium WebDriver
- Pytest
- OpenPyXL
- ChromeDriver
- Excel
- Pytest HTML

---

## Application Under Test

**Website:** https://www.saucedemo.com/

---

## Functionalities Tested

### 1. Login Testing
- Reads multiple usernames and passwords from Excel.
- Enters login credentials automatically.
- Validates successful login.
- Verifies error messages for unsuccessful login attempts.

### 2. Add to Cart
- Adds Sauce Labs Backpack to the cart.
- Adds Sauce Labs Bike Light to the cart.
- Validates the cart item count.

### 3. Cart Management
- Opens the shopping cart.
- Continues shopping.
- Verifies the number of products added.

### 4. Checkout Testing
- Proceeds to checkout.
- Reads customer details from Excel.
- Enters first name, last name, and postal code.
- Continues to the order overview page.

### 5. Order Confirmation
- Completes the order.
- Validates the success message: "Thank you for your order!"

### 6. Logout Testing
- Navigates back to the products page.
- Opens the navigation menu.
- Performs logout successfully.

---

## Data-Driven Testing Using Excel

The project uses an Excel file named `data.xlsx` with two worksheets:

**1. Login Sheet**
- Username
- Password

**2. User Data Sheet**
- First Name
- Last Name
- Postal Code

The OpenPyXL library reads the Excel data and Pytest parametrization executes test cases using multiple data records.

---

## Framework Design

**Page Object Model (POM)**

The project uses a class named `saucedemo` to organize reusable web page actions into methods, such as:
- `enter_username()`
- `enter_password()`
- `enter_login_button()`
- `add_cart()`
- `check_cart_count()`
- `checkout()`
- `user_data()`
- `finish()`
- `logout()`

---

## Project Structure

```text
SauceDemo_Test_Automation/
│
├── testpage.py
├── data.xlsx
├── README.md
└── report.html
```

---

## Installation

Install the required Python libraries:

```bash
pip install selenium pytest openpyxl pytest-html
```

---

## How to Run the Tests

Execute the test cases using:

```bash
python -m pytest testpage.py -v -s
```

---

## Generate HTML Report

To generate the HTML test execution report:

```bash
python -m pytest testpage.py -v -s --html=report.html --self-contained-html
```

Open `report.html` in a browser to view the test results.

---

## Key Learning Outcomes

- Understanding Selenium WebDriver automation.
- Implementing the Page Object Model (POM).
- Performing data-driven testing using Excel.
- Automating login and checkout workflows.
- Using Pytest parametrization for multiple test cases.
- Implementing explicit waits using WebDriverWait.
- Validating web elements and application responses.
- Generating HTML test execution reports.
