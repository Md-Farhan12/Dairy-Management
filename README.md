# 🥛 Milk Traceability System

A Python-based console application developed to track the complete journey of milk from farmers to packaged products. This project demonstrates the concepts of Object-Oriented Programming (OOP), file handling, JSON data storage, and basic traceability management.

---

## 📌 Features

- 👨‍🌾 Farmer Management
  - Add Farmer
  - View Farmers
  - Search Farmer
  - Update Farmer
  - Delete Farmer

- 🥛 Milk Collection
  - Collect milk from farmers
  - Create milk batch
  - View and search batches

- ✅ Quality Testing
  - Record quality test results
  - Check fat percentage and SNF
  - View quality reports

- 🏭 Milk Processing
  - Pasteurization
  - Homogenization
  - Standardization

- 📦 Packaging
  - Package processed milk
  - Generate product details
  - View packaged products

- 🔍 Traceability
  - Trace milk using Batch ID
  - Trace product using Product ID

- 📊 Reports
  - Farmer Report
  - Batch Report
  - System Summary

---

## 🛠 Technologies Used

- Python 3
- JSON
- Object-Oriented Programming (OOP)
- File Handling

---

## 📂 Project Structure

```
Milk_Traceability_System/
│
├── main.py
├── menu.py
├── auth.py
├── sample_data.py
│
├── models/
│   ├── farmer.py
│   ├── milk_batch.py
│   ├── collection.py
│   └── dairy.py
│
├── services/
│   ├── farmer_service.py
│   ├── collection_service.py
│   ├── quality_service.py
│   ├── processing_service.py
│   ├── packaging_service.py
│   └── trace_service.py
│
├── database/
│   ├── farmers.json
│   ├── milk_batches.json
│   ├── collection_centers.json
│   ├── quality_reports.json
│   ├── processed_milk.json
│   └── packaged_products.json
│
├── utils/
│   ├── file_handler.py
│   ├── id_generator.py
│   └── validator.py
│
├── reports/
│   └── report_generator.py
│
└── README.md
```

---

## 🚀 How to Run

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Open the project folder.

```bash
cd Milk_Traceability_System
```

3. Run the application.

```bash
python main.py
```

or

```bash
python3 main.py
```

---

## 🔐 Default Login

| Username | Password |
|----------|----------|
| admin | admin |
| farmer | 1234 |
| collection | 1234 |
| quality | 1234 |
| dairy | 1234 |

---

## 📚 OOP Concepts Used

- Classes and Objects
- Encapsulation
- Inheritance
- Abstraction
- Polymorphism

---

## 💾 Data Storage

All records are stored in JSON files located inside the `database/` folder.

- farmers.json
- milk_batches.json
- collection_centers.json
- quality_reports.json
- processed_milk.json
- packaged_products.json

---

## 🎯 Project Workflow

```
Farmer
    │
    ▼
Milk Collection
    │
    ▼
Quality Testing
    │
    ▼
Milk Processing
    │
    ▼
Packaging
    │
    ▼
Traceability Report
```

---

## 👨‍💻 Developed By

**Mohamed Farhan**  
Milk Traceability System  
Python Mini Project
