import csv
import datetime

data =[
    ["Name", "Age", "City"],
    ["Ravi", 17, "Nepal"],
    ["Sita", 29, "India"]
]
with open("data.csv", "w", newline="")as file:
    writer =csv.writer(file)
    writer.writerows(data)
    print("Data written to data.csv successfully.")
    Time=datetime.datetime.now()
    print("The current time is:", Time)
