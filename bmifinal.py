import tkinter as tk
from tkinter import messagebox
# final
bmi_title = ""
bmi_goal = ""
bmi_do = ""
bmi_avoid = ""
bmi_color = "#333"


def calculate_bmi():
    global bmi_title, bmi_goal, bmi_do, bmi_avoid, bmi_color

    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get()) / 100

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = weight / (height * height)

        if bmi < 18.5:
            status = "น้ำหนักน้อย"
            bmi_color = "#3498db"
            bmi_title = "🔵 น้ำหนักน้อย (BMI < 18.5)"
            bmi_goal = "เพิ่มน้ำหนักอย่างแข็งแรง"
            bmi_do = (
                "• กินให้ครบ 3 มื้อ + มื้อว่าง\n"
                "• เพิ่มโปรตีน (ไข่ ปลา อกไก่ นม)\n"
                "• เวทเทรนนิ่ง 3–4 วัน/สัปดาห์\n"
                "• นอนอย่างน้อย 7–8 ชั่วโมง"
            )
            bmi_avoid = (
                "• กินแต่ของหวาน\n"
                "• Cardio หนักเกินไป"
            )

        elif bmi < 25:
            status = "น้ำหนักปกติ"
            bmi_color = "#2ecc71"
            bmi_title = "🟢 น้ำหนักปกติ (BMI 18.5–24.9)"
            bmi_goal = "รักษาสุขภาพและรูปร่าง"
            bmi_do = (
                "• กินครบ 5 หมู่ คุมปริมาณ\n"
                "• Cardio 150 นาที/สัปดาห์\n"
                "• เวทเทรนนิ่ง 2–3 วัน\n"
                "• ดื่มน้ำ 2–3 ลิตร/วัน"
            )
            bmi_avoid = (
                "• หวาน มัน เค็มเกินไป\n"
                "• นั่งนาน ไม่ขยับตัว"
            )

        elif bmi < 30:
            status = "น้ำหนักเกิน"
            bmi_color = "#f1c40f"
            bmi_title = "🟡 น้ำหนักเกิน (BMI 25–29.9)"
            bmi_goal = "ลดไขมันอย่างต่อเนื่อง"
            bmi_do = (
                "• ลดแป้งขัดขาว น้ำหวาน ของทอด\n"
                "• เพิ่มผักครึ่งจานทุกมื้อ\n"
                "• Cardio 30–45 นาที / 4–5 วัน\n"
                "• เวทเพื่อรักษากล้ามเนื้อ"
            )
            bmi_avoid = (
                "• กินจุกจิกตอนดึก\n"
                "• เครื่องดื่มแอลกอฮอล์"
            )

        else:
            status = "อ้วน"
            bmi_color = "#e74c3c"
            bmi_title = "🔴 อ้วน (BMI ≥ 30)"
            bmi_goal = "ลดน้ำหนักอย่างปลอดภัย"
            bmi_do = (
                "• คุมอาหารอย่างจริงจัง\n"
                "• ลดของทอด น้ำตาล เครื่องดื่มหวาน\n"
                "• เดินหรือออกกำลังกายเบา ๆ สม่ำเสมอ\n"
                "• IF 16/8 (ถ้าไม่มีโรคประจำตัว)"
            )
            bmi_avoid = (
                "• อดอาหารหักโหม\n"
                "• ออกกำลังกายหนักทันที"
            )

        result_label.config(
            text=f"BMI = {bmi:.2f}\nสถานะ: {status}",
            fg=bmi_color
        )
        detail_btn.config(state="normal")

    except ValueError:
        messagebox.showerror("ผิดพลาด", "กรุณากรอกตัวเลขให้ถูกต้อง")


def show_detail():
    detail = tk.Toplevel(root)
    detail.title("คำแนะนำสุขภาพ")
    detail.geometry("520x520")
    detail.configure(bg="#ecf0f1")

    canvas = tk.Canvas(detail, bg="#ecf0f1", highlightthickness=0)
    scrollbar = tk.Scrollbar(detail, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg="#ecf0f1")

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # คำแนะนำ
    card = tk.Frame(scroll_frame, bg="white", padx=20, pady=20)
    card.pack(padx=20, pady=20, fill="x")

    tk.Label(
        card, text=bmi_title,
        font=("Segoe UI", 16, "bold"),
        fg=bmi_color, bg="white"
    ).pack(anchor="w", pady=(0, 10))

    tk.Label(
        card, text=f"🎯 เป้าหมาย: {bmi_goal}",
        font=("Segoe UI", 12),
        bg="white"
    ).pack(anchor="w", pady=5)

    tk.Label(
        card, text="✅ ควรทำ",
        font=("Segoe UI", 13, "bold"),
        bg="white"
    ).pack(anchor="w", pady=(15, 5))

    tk.Label(
        card, text=bmi_do,
        font=("Segoe UI", 11),
        justify="left",
        bg="white"
    ).pack(anchor="w")

    tk.Label(
        card, text="⚠️ ควรเลี่ยง",
        font=("Segoe UI", 13, "bold"),
        bg="white"
    ).pack(anchor="w", pady=(15, 5))

    tk.Label(
        card, text=bmi_avoid,
        font=("Segoe UI", 11),
        justify="left",
        bg="white"
    ).pack(anchor="w")


#UI
root = tk.Tk()
root.title("BMI Calculator")
root.state("zoomed")
root.configure(bg="#ecf0f1")

card = tk.Frame(root, bg="white")
card.place(relx=0.5, rely=0.5, anchor="center", width=460, height=520)

tk.Label(card, text="💪 BMI Calculator", font=("Segoe UI", 22, "bold"), bg="white").pack(pady=20)

tk.Label(card, text="น้ำหนัก (กิโลกรัม)", bg="white").pack()
weight_entry = tk.Entry(card, font=("Segoe UI", 14), justify="center")
weight_entry.pack(pady=8)

tk.Label(card, text="ส่วนสูง (เซนติเมตร)", bg="white").pack()
height_entry = tk.Entry(card, font=("Segoe UI", 14), justify="center")
height_entry.pack(pady=8)

tk.Button(
    card, text="คำนวณ BMI",
    font=("Segoe UI", 14, "bold"),
    bg="#6c63ff", fg="white", bd=0,
    command=calculate_bmi
).pack(pady=20, ipadx=30, ipady=8)

result_label = tk.Label(
    card, text="กรอกข้อมูลแล้วกดคำนวณ",
    bg="#f3f4ff", font=("Segoe UI", 14),
    width=32, height=3
)
result_label.pack(pady=10)

detail_btn = tk.Button(
    card, text="ดูคำแนะนำ",
    font=("Segoe UI", 12),
    bg="#95a5a6", fg="white", bd=0,
    state="disabled",
    command=show_detail
)
detail_btn.pack(pady=10, ipadx=20, ipady=6)

root.mainloop()
