import pandas as pd 
import numpy as np 
from sklearn.model_selection import train_test_split 
from sklearn.ensemble import RandomForestClassifier 
from sklearn.metrics import classification_report, accuracy_score 
import tkinter as tk 
from tkinter import messagebox 

#Load dataset 
data = pd.read_csv(r"C:\Users\Lucky Infotech\Desktop\sales\advertising.csv") 
print(data.head())

bins = [0, 10, 15, np.inf] 
labels = ["Low", "Medium", "High"] 
data["SalesCategory"] = pd.cut(data["Sales"], bins=bins, labels=labels) 

X = data.drop(["Sales", "SalesCategory"], axis=1) 
y = data["SalesCategory"] 

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) 

model = RandomForestClassifier(random_state=42) 
model.fit(X_train, y_train) 

y_pred = model.predict(X_test) 
print(" Classification Report:\n") 
print(classification_report(y_test, y_pred)) 
print(" Accuracy:", accuracy_score(y_test, y_pred)) 

def predict_sales_category(): 
    try: 
        tv = float(tv_entry.get()) 
        radio = float(radio_entry.get()) 
        newspaper = float(newspaper_entry.get()) 

        
        new_data = pd.DataFrame([[tv, radio, newspaper]], 
                                columns=["TV", "Radio", "Newspaper"]) 
        prediction = model.predict(new_data)[0] 

        result_label.config(text=f"Predicted Sales Category: {prediction}") 
    except ValueError: 
        messagebox.showerror("Invalid input", "Please enter valid numeric values.") 

def clear_fields(): 
    tv_entry.delete(0, tk.END) 
    radio_entry.delete(0, tk.END) 
    newspaper_entry.delete(0, tk.END) 
    result_label.config(text="") 

root = tk.Tk() 
root.title("Sales Prediction System (Classification)") 
root.geometry("450x350") 
root.configure(bg="lightgray") 

title_label = tk.Label(root, text="Sales Prediction (Classification)", 
                       font=("Arial", 14, "bold"), bg="lightgray", fg="blue") 
title_label.pack(pady=15) 

frame = tk.Frame(root, bg="lightgray") 
frame.pack(pady=10) 

tk.Label(frame, text="TV Advertising Spend:", font=("Arial", 11), bg="lightgray").grid(row=0, column=0, pady=8, sticky="w") 
tv_entry = tk.Entry(frame, font=("Arial", 11)) 
tv_entry.grid(row=0, column=1, pady=8) 

tk.Label(frame, text="Radio Advertising Spend:", font=("Arial", 11), bg="lightgray").grid(row=1, column=0, pady=8, sticky="w") 
radio_entry = tk.Entry(frame, font=("Arial", 11)) 
radio_entry.grid(row=1, column=1, pady=8) 

tk.Label(frame, text="Newspaper Advertising Spend:", font=("Arial", 11), bg="lightgray").grid(row=2, column=0, pady=8, sticky="w") 
newspaper_entry = tk.Entry(frame, font=("Arial", 11)) 
newspaper_entry.grid(row=2, column=1, pady=8) 

btn_frame = tk.Frame(root, bg="lightgray") 
btn_frame.pack(pady=10) 

predict_btn = tk.Button(btn_frame, text="Predict Category", command=predict_sales_category, 
                        bg="green", fg="white", font=("Arial", 11, "bold"), width=15) 
predict_btn.grid(row=0, column=0, padx=10) 

clear_btn = tk.Button(btn_frame, text="Clear", command=clear_fields, 
                      bg="red", fg="white", font=("Arial", 11, "bold"), width=10) 
clear_btn.grid(row=0, column=1, padx=10) 

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), 
                        bg="lightgray", fg="darkblue") 
result_label.pack(pady=20) 

root.lift() 
root.attributes('-topmost', True) 
root.after_idle(root.attributes, '-topmost', False) 

root.mainloop()
