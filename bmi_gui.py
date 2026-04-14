import tkinter as tk
from tkinter import messagebox
import csv
import matplotlib.pyplot as plt

FILE_NAME = "bmi_data.csv"

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = weight / (height ** 2)
        category = get_category(bmi)

        result_label.config(text=f"BMI: {bmi:.2f} ({category})")

        save_data(weight, height, bmi)

    except ValueError:
        messagebox.showerror("Error", "Enter valid positive numbers!")

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 24.9:
        return "Normal"
    elif bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def save_data(weight, height, bmi):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([weight, height, bmi])

def show_graph():
    bmi_values = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                bmi_values.append(float(row[2]))

        if not bmi_values:
            raise Exception

        plt.plot(bmi_values, marker='o')
        plt.title("BMI Trend")
        plt.xlabel("Entries")
        plt.ylabel("BMI")
        plt.show()

    except:
        messagebox.showinfo("Info", "No data available!")

# GUI Setup
root = tk.Tk()
root.title("BMI Calculator")

tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Height (m)").pack()
height_entry = tk.Entry(root)
height_entry.pack()

tk.Button(root, text="Calculate BMI", command=calculate_bmi).pack(pady=5)
tk.Button(root, text="Show Graph", command=show_graph).pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()