CSV Cleaner CLI Tool

Demo Link:https://drive.google.com/file/d/1kcn95ORX_rfkd4agDW3S_F2n-T5KJlGB/view?usp=drivesdk

A simple Python command-line tool to clean CSV files by:
1.Dropping rows with missing values
2. Lowercasing all text
3. Stripping extra spaces

Features
1.Removes empty rows (null values)
2.Cleans text fields (lowercase + strip spaces)
3.Saves the cleaned version as a new CSV

Installation
Clone the repo:
git clone https://github.com/your-username/csv-cleaner.git
cd csv-cleaner


Create virtual environment:
python -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows


Install dependencies:
pip install -r requirements.txt

 Usage:

Run the tool from terminal:
python cleaner.py input.csv output.csv

Example:
python cleaner.py students.csv students_cleaned.csv

 Example:
Input: students.csv
Name,Age,City
sameer,21,hyderabad
ali,,chennai
ravi,22,Bangalore 
sara,23,Delhi

Output: students_cleaned.csv
name,age,city
sameer,21,hyderabad
ravi,22,bangalore
sara,23,delhi

 Requirements
Python 3.8+
Pandas

requirements.txt:
pandas

 Author

Sameer – Python Developer in progress 🚀
Week 2 Project (CSV Cleaner CLI Tool)
