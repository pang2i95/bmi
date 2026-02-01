import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get()) / 100

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = weight / (height * height)

        if bmi < 18.5:
            status = "น้ำหนักน้อย ควรกินให้ครบ เวทเทรนนิ่ง"
            color = "#3498db"
        elif bmi < 25:
            status = "ปกติ คุมอาหาร ออกกำลังกายสม่ำเสมอ"
            color = "#2ecc71"
        elif bmi < 30:
            status = "น้ำหนักเกิน ลดหวานมัน ออกกำลังกายมากขึ้น"
            color = "#f1c40f"
        else:
            status = "อ้วน ปรึกษาผู้เชี่ยวชาญ + ทำ IF"
            color = "#e74c3c"

        result_label.config(
            text=f"BMI = {bmi:.2f}\n{status}",
            fg=color
        )

    except ValueError:
        messagebox.showerror("ผิดพลาด", "กรุณากรอกตัวเลขให้ถูกต้อง")


root = tk.Tk()
root.title("BMI Calculator")
root.state("zoomed")          # ⭐ เต็มจอ
root.configure(bg="#ecf0f1")
root.resizable(True, True)


card = tk.Frame(root, bg="white", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=400, height=420)


title = tk.Label(
    card,
    text="💪 BMI Calculator",
    font=("Segoe UI", 22, "bold"),
    bg="white",
    fg="#2c3e50"
)
title.pack(pady=20)


tk.Label(card, text="น้ำหนัก (กิโลกรัม)", bg="white", fg="#555").pack()
weight_entry = tk.Entry(card, font=("Segoe UI", 14), justify="center")
weight_entry.pack(pady=8)


tk.Label(card, text="ส่วนสูง (เซนติเมตร)", bg="white", fg="#555").pack()
height_entry = tk.Entry(card, font=("Segoe UI", 14), justify="center")
height_entry.pack(pady=8)


calc_btn = tk.Button(
    card,
    text="คำนวณ BMI",
    font=("Segoe UI", 14, "bold"),
    bg="#6c63ff",
    fg="white",
    bd=0,
    activebackground="#554eea",
    cursor="hand2",
    command=calculate_bmi
)
calc_btn.pack(pady=20, ipadx=30, ipady=8)


result_label = tk.Label(
    card,
    text="กรอกข้อมูลแล้วกดคำนวณ",
    font=("Segoe UI", 14),
    bg="#f3f4ff",
    fg="#333",
    width=30,
    height=4
)
result_label.pack(pady=15)


root.mainloop()
