# ☁️ Cloud-Storage-with-Boto3

A Python-based cloud storage project that demonstrates how to interact with **Amazon S3** using **Boto3**. This project allows users to securely upload, download, list, and manage CSV files stored in an Amazon S3 bucket. It also integrates **Pandas** for reading and analyzing CSV data.

---

## 📌 Project Overview

This project showcases how to connect Python applications with Amazon S3 using the Boto3 SDK. It provides a simple workflow for cloud file management and demonstrates secure authentication using AWS CLI and IAM credentials.

---

## ✨ Features

* Upload CSV files to Amazon S3
* Download files from Amazon S3
* List all files available in an S3 bucket
* Read and analyze CSV data using Pandas
* Secure authentication with AWS CLI & IAM
* Easy-to-understand Python implementation

---

## 🛠️ Technologies Used

* Python
* Amazon S3
* Boto3
* AWS CLI
* AWS IAM
* Pandas
* Git & GitHub

---

## 📂 Project Structure

```text
Cloud-Storage-with-Boto3/
│── app.py
│── students.csv
│── README.md
│── requirements.txt
│── .gitignore
└── screenshots/
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Cloud-Storage-with-Boto3.git
cd Cloud-Storage-with-Boto3
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure AWS CLI

```bash
aws configure
```

Provide:

* AWS Access Key ID
* AWS Secret Access Key
* Region: `ap-south-1`
* Output Format: `json`

### 4. Run the Project

```bash
python app.py
```

---

## 📊 Sample Dataset

The project uses a sample **students.csv** dataset with the following columns:

* Student_ID
* Name
* Age
* Gender
* Course
* Branch
* Semester
* City
* Marks
* Attendance

---

## 📈 Learning Outcomes

Through this project, you will learn:

* Working with Amazon S3 using Boto3
* Configuring AWS CLI
* IAM authentication
* Uploading and downloading files
* Managing cloud storage using Python
* Reading and processing CSV files with Pandas

---

## 🔮 Future Enhancements

* Search student records
* Add, update, and delete student data
* Automatic CSV synchronization with S3
* Streamlit-based user interface
* Analytics dashboard
* File version management

---

## 👩‍💻 Author

**Gungun Goyal**

B.Tech – Computer Science (Artificial Intelligence)

Arya College of Engineering, Jaipur

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.
