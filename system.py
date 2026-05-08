""" System module for managing hospital operations and patient records. 
This module provides functionalities for adding patients, managing appointments, and handling medical records. It also includes features for billing and insurance management.

Classes:
- Patient: Represents a patient in the hospital system.
- Appointment: Represents an appointment between a patient and a healthcare provider.
- Billing: Handles billing and insurance management for patients.
"""
"""
Professional Hospital Management System
Improved Structure Version
"""

import json
import datetime
import os
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from tkcalendar import DateEntry

BASE_DIR = "HospitalSystem"
PATIENT_DIR = os.path.join(BASE_DIR, "Patients")
APPOINTMENT_DIR = os.path.join(BASE_DIR, "Appointments")
BILL_DIR = os.path.join(BASE_DIR, "Bills")

os.makedirs(PATIENT_DIR, exist_ok=True)
os.makedirs(APPOINTMENT_DIR, exist_ok=True)
os.makedirs(BILL_DIR, exist_ok=True)


PRICE_MENU = {
    "consultation": {"general": 25, "specialist": 50, "emergency": 70, "follow_up": 15},
    "room": {"standard": 80, "semi_private": 120, "private": 180, "vip": 300, "icu": 450},
    "lab_tests": {"blood_test": 20, "full_blood_panel": 45, "xray": 40, "ultrasound": 70, "ct_scan": 250, "mri": 450},
    "medication": {"antibiotic": 5, "painkiller_injection": 8, "iv_fluid": 12, "vaccine": 25},
    "procedure": {"stitching": 60, "endoscopy": 300, "normal_delivery": 900,
                  "appendix_surgery": 1200, "c_section": 1800}
}


# ================= PATIENT =================

class Patient:

    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
        self.filepath = os.path.join(PATIENT_DIR, f"{self.name}_record.json")
        try:
            with open(self.filepath,'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        with open(self.filepath,'w') as f:
            json.dump(data,f,indent=4)
    def add_medical_record(self, diagnosis, treatment, medications):
        try:
            with open(self.filepath, "r") as f:
                records = json.load(f)
        except FileNotFoundError:
            records = []

        record = {
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "diagnosis": diagnosis,
            "treatment": treatment,
            "medications": medications
        }

        records.append(record)

        with open(self.filepath, "w") as f:
            json.dump(records, f, indent=4)

        return "Medical record added successfully."

    def get_medical_records(self):

        # If file doesn't exist → return empty list
        if not os.path.exists(self.filepath):
            return []

        # If file is empty → return empty list
        if os.path.getsize(self.filepath) == 0:
            return []

        with open(self.filepath, "r") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                return []

        return data

    def __str__(self):
        return f"Patient: {self.name} | Age: {self.age} | Gender: {self.gender}"


# ================= APPOINTMENT =================

class Appointment:

    def __init__(self, patient_name):
        self.patient_name = patient_name
        self.filepath = os.path.join(APPOINTMENT_DIR, f"{self.patient_name}_appointments.json")

    def schedule(self, doctor, date_time):
        try:
            with open(self.filepath, "r") as f:
                appointments = json.load(f)
        except FileNotFoundError:
            appointments = []

        appointments.append({
            "doctor": doctor,
            "date": date_time
        })

        with open(self.filepath, "w") as f:
            json.dump(appointments, f, indent=4)

        return "Appointment scheduled successfully."

    def view(self):
        try:
            with open(self.filepath, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def cancel_all(self):
        try:
            os.remove(self.filepath)
            return "All appointments cancelled."
        except FileNotFoundError:
            return "No appointments found."


# ================= BILL =================

class Bill:

    def __init__(self, patient_name):
        self.patient_name = patient_name
        self.filepath = os.path.join(BILL_DIR, f"{self.patient_name}_bill.json")

    def add_item(self, category, item_name, qty):

        if category not in PRICE_MENU:
            return "Invalid category."

        if item_name not in PRICE_MENU[category]:
            return "Invalid item."

        try:
            with open(self.filepath, "r") as f:
                bill = json.load(f)
        except FileNotFoundError:
            bill = []

        price = PRICE_MENU[category][item_name] * qty

        bill.append({
            "category": category,
            "item": item_name,
            "quantity": qty,
            "price": price
        })

        with open(self.filepath, "w") as f:
            json.dump(bill, f, indent=4)

        return "Item added to bill."

    def calculate_total(self):
        try:
            with open(self.filepath, "r") as f:
                bill = json.load(f)
        except FileNotFoundError:
            return 0

        return sum(item["price"] for item in bill)

    def get_bill(self):
        try:
            with open(self.filepath, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def clear_bill(self):
        try:
            os.remove(self.filepath)
            return "Bill cleared."
        except FileNotFoundError:
            return "No bill found."

class Account:
    def __init__(self,username,password):
        self.username = username
        self.password = password
        self.FILEPATH = os.join(BASE_DIR,)
        
# ================= GUI SYSTEM =================

class HospitalGUI:
    

    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1000x600")

        self.selected_patient = None

        self.create_layout()
    # Doctor
    def load_doctors(self):
        try:
            with open("doctors.json", "r") as file:
                data = json.load(file)
                return data["doctors"]
        except:
            return []
    # ================= Layout =================

    def create_layout(self):

        # LEFT PANEL - Patient List
        left_frame = tk.Frame(self.root, width=250)
        left_frame.pack(side="left", fill="y", padx=5, pady=5)

        tk.Label(left_frame, text="Patients", font=("Arial", 14, "bold")).pack(pady=5)

        self.patient_listbox = tk.Listbox(left_frame)
        self.patient_listbox.pack(fill="both", expand=True)
        self.patient_listbox.bind("<<ListboxSelect>>", self.select_patient)

        tk.Button(left_frame, text="Add Patient",
                  command=self.add_patient).pack(fill="x", pady=2)

        tk.Button(left_frame, text="Refresh",
                  command=self.refresh_patients).pack(fill="x", pady=2)

        # RIGHT PANEL - Tabs
        right_frame = tk.Frame(self.root)
        right_frame.pack(side="right", fill="both", expand=True)

        self.tabs = ttk.Notebook(right_frame)
        self.tabs.pack(fill="both", expand=True)

        self.create_patient_tab()
        self.create_appointment_tab()
        self.create_bill_tab()

        self.refresh_patients()

    # ================= Patient Tab =================

    def create_patient_tab(self):
        self.patient_tab = tk.Frame(self.tabs)
        self.tabs.add(self.patient_tab, text="Medical Records")

        self.record_text = tk.Text(self.patient_tab)
        self.record_text.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(self.patient_tab,
                                 command=self.record_text.yview)
        scrollbar.pack(side="right", fill="y")

        self.record_text.config(yscrollcommand=scrollbar.set)

        tk.Button(self.patient_tab,
                  text="Add Medical Record",
                  command=self.add_medical_record).pack(pady=5)

    # ================= Appointment Tab =================

    def create_appointment_tab(self):
        self.appointment_tab = tk.Frame(self.tabs)
        self.tabs.add(self.appointment_tab, text="Appointments")

        # ===== Top Input Section =====
        top_frame = tk.Frame(self.appointment_tab)
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Doctor:").grid(row=0, column=0, padx=5)

        doctors = self.load_doctors()

        self.doctor_combo = ttk.Combobox(top_frame, values=doctors, state="readonly")
        self.doctor_combo.grid(row=0, column=1, padx=5)

        tk.Label(top_frame, text="Date & Time:").grid(row=0, column=2, padx=5)

        self.date_entry = DateEntry(top_frame, width=12, background='darkblue', 
                                    foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        self.date_entry.grid(row=0, column=3, padx=5)

        tk.Button(top_frame,
                text="Add Appointment",
                command=self.add_appointment_gui).grid(row=0, column=4, padx=10)

        # ===== Appointment Display Area =====
        self.appointment_text = tk.Text(self.appointment_tab, height=15)
        self.appointment_text.pack(fill="both", expand=True, padx=10, pady=10)

        # ===== Bottom Buttons =====
        bottom_frame = tk.Frame(self.appointment_tab)
        bottom_frame.pack(pady=5)

        tk.Button(bottom_frame,
                text="Refresh",
                command=self.view_appointments_gui).pack(side="left", padx=10)

        tk.Button(bottom_frame,
                text="Cancel All",
                command=self.cancel_appointments_gui).pack(side="left", padx=10)
    def add_appointment_gui(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        doctor = self.doctor_combo.get()
        date = self.date_entry.get()

        if not doctor or not date:
            messagebox.showerror("Error", "Fill all fields.")
            return

        app = Appointment(self.selected_patient)
        result = app.schedule(doctor, date)

        messagebox.showinfo("Success", result)

        self.doctor_combo.set("")
        self.date_entry.delete(0, tk.END)

        self.view_appointments_gui()


    def view_appointments_gui(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        self.appointment_text.delete("1.0", tk.END)

        app = Appointment(self.selected_patient)
        appointments = app.view()

        if not appointments:
            self.appointment_text.insert(tk.END, "No appointments found.")
            return

        for index, a in enumerate(appointments, start=1):
            self.appointment_text.insert(
                tk.END,
                f"{index}. Doctor: {a['doctor']}\n"
                f"   Date: {a['date']}\n\n"
            )


    def cancel_appointments_gui(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        app = Appointment(self.selected_patient)
        result = app.cancel_all()

        messagebox.showinfo("Result", result)

        self.appointment_text.delete("1.0", tk.END)

    # ================= Bill Tab =================

    def create_bill_tab(self):
        self.bill_tab = tk.Frame(self.tabs)
        self.tabs.add(self.bill_tab, text="Billing")

        # ===== Top Frame (Menu Selection) =====
        top_frame = tk.Frame(self.bill_tab)
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Category:").grid(row=0, column=0, padx=5)

        self.category_combo = ttk.Combobox(
            top_frame,
            values=list(PRICE_MENU.keys()),
            state="readonly"
        )
        self.category_combo.grid(row=0, column=1, padx=5)
        self.category_combo.bind("<<ComboboxSelected>>", self.update_items)

        tk.Label(top_frame, text="Item:").grid(row=0, column=2, padx=5)

        self.item_combo = ttk.Combobox(
            top_frame,
            state="readonly"
        )
        self.item_combo.grid(row=0, column=3, padx=5)

        tk.Label(top_frame, text="Quantity:").grid(row=0, column=4, padx=5)

        self.qty_entry = tk.Entry(top_frame, width=5)
        self.qty_entry.grid(row=0, column=5, padx=5)

        tk.Button(top_frame,
                text="Add to Bill",
                command=self.add_selected_item).grid(row=0, column=6, padx=10)

        # ===== Bill Display Area =====
        self.bill_text = tk.Text(self.bill_tab, height=15)
        self.bill_text.pack(fill="both", expand=True, padx=10, pady=10)

        # Bottom Buttons
        bottom_frame = tk.Frame(self.bill_tab)
        bottom_frame.pack(pady=5)

        tk.Button(bottom_frame,
                text="Refresh Bill",
                command=self.view_bill).pack(side="left", padx=10)

        tk.Button(bottom_frame,
                text="Clear Bill",
                command=self.clear_bill).pack(side="left", padx=10)

    # ================= Functional Methods =================

    def refresh_patients(self):
        self.patient_listbox.delete(0, tk.END)
        for file in os.listdir(PATIENT_DIR):
            if file.endswith("_record.json"):
                name = file.replace("_record.json", "")
                self.patient_listbox.insert(tk.END, name)

    def add_patient(self):
        name = simpledialog.askstring("Patient Name", "Enter name:")
        age = simpledialog.askstring("Age", "Enter age:")
        gender = simpledialog.askstring("Gender", "Enter gender:")

        if name:
            Patient(name, age, gender)
            messagebox.showinfo("Success", "Patient added.")
            self.refresh_patients()

    def select_patient(self, event):
        selection = self.patient_listbox.curselection()
        if selection:
            self.selected_patient = self.patient_listbox.get(selection[0])
            self.display_medical_records()

    def add_medical_record(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        diagnosis = simpledialog.askstring("Diagnosis", "Enter diagnosis:")
        treatment = simpledialog.askstring("Treatment", "Enter treatment:")
        meds = simpledialog.askstring("Medications",
                                      "Enter medications (comma separated):")

        if diagnosis and treatment and meds:
            patient = Patient(self.selected_patient, "", "")
            result = patient.add_medical_record(
                diagnosis,
                treatment,
                [m.strip() for m in meds.split(",")]
            )
            messagebox.showinfo("Success", result)
            self.display_medical_records()

    def display_medical_records(self):
        self.record_text.delete("1.0", tk.END)

        patient = Patient(self.selected_patient, "", "")
        records = patient.get_medical_records()

        if not records:
            self.record_text.insert(tk.END, "No medical records found.")
            return

        for record in records:
            self.record_text.insert(tk.END, "-" * 40 + "\n")
            self.record_text.insert(tk.END, f"Date: {record['date']}\n")
            self.record_text.insert(tk.END, f"Diagnosis: {record['diagnosis']}\n")
            self.record_text.insert(tk.END, f"Treatment: {record['treatment']}\n")
            self.record_text.insert(
                tk.END,
                f"Medications: {', '.join(record['medications'])}\n\n"
            )

    # ================= Appointment =================

    def schedule_appointment(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        doctor = simpledialog.askstring("Doctor", "Enter doctor name:")
        date = simpledialog.askstring("Date", "Enter date & time:")

        if doctor and date:
            app = Appointment(self.selected_patient)
            result = app.schedule(doctor, date)
            messagebox.showinfo("Success", result)

    def view_appointments(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        app = Appointment(self.selected_patient)
        appointments = app.view()

        if not appointments:
            messagebox.showinfo("Appointments", "No appointments found.")
            return

        output = ""
        for a in appointments:
            output += f"Doctor: {a['doctor']}\nDate: {a['date']}\n\n"

        messagebox.showinfo("Appointments", output)

    def cancel_appointments(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        app = Appointment(self.selected_patient)
        result = app.cancel_all()
        messagebox.showinfo("Result", result)

    # ================= Billing =================

    def add_bill_item(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        category = simpledialog.askstring("Category", "Enter category:")
        item = simpledialog.askstring("Item", "Enter item name:")
        qty = simpledialog.askinteger("Quantity", "Enter quantity:")

        if category and item and qty:
            bill = Bill(self.selected_patient)
            result = bill.add_item(category, item, qty)
            messagebox.showinfo("Result", result)

    def view_bill(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        self.bill_text.delete("1.0", tk.END)

        bill = Bill(self.selected_patient)
        items = bill.get_bill()
        total = bill.calculate_total()

        if not items:
            self.bill_text.insert(tk.END, "No bill found.")
            return

        for item in items:
            self.bill_text.insert(
                tk.END,
                f"{item['category']} - {item['item']} "
                f"x{item['quantity']} = ${item['price']}\n"
            )

        self.bill_text.insert(tk.END, "\n" + "-" * 30 + "\n")
        self.bill_text.insert(tk.END, f"TOTAL: ${total}")
        
    def clear_bill(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        bill = Bill(self.selected_patient)
        result = bill.clear_bill()
        messagebox.showinfo("Result", result)
        self.bill_text.delete("1.0", tk.END)
        
    def update_items(self, event):
        category = self.category_combo.get()
        if category in PRICE_MENU:
            items = list(PRICE_MENU[category].keys())
            self.item_combo['values'] = items
            self.item_combo.set("")
            
    def add_selected_item(self):
        if not self.selected_patient:
            messagebox.showerror("Error", "Select a patient first.")
            return

        category = self.category_combo.get()
        item = self.item_combo.get()
        qty = self.qty_entry.get()

        if not category or not item or not qty:
            messagebox.showerror("Error", "Fill all fields.")
            return

        try:
            qty = int(qty)
        except ValueError:
            messagebox.showerror("Error", "Quantity must be number.")
            return

        bill = Bill(self.selected_patient)
        result = bill.add_item(category, item, qty)

        messagebox.showinfo("Result", result)
        self.view_bill()

# ================= RUN =================

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalGUI(root)
    root.mainloop()