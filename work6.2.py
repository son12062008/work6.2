import tkinter as tk

# ฟังก์ชันแสดงผลเมื่อกดปุ่ม
def show_details():
    # ดึงค่าจากช่องกรอกข้อมูล
    name = entry_name.get()
    grade = entry_grade.get()
    student_id = entry_student_id.get()

    # แสดงผลใน Label
    label_result.config(text=f"ชื่อ: {name}\nชั้น: {grade}\nเลขที่: {student_id}")

# สร้างหน้าต่างหลัก
window = tk.Tk()
window.title("แสดงข้อมูลนักเรียน")

# สร้าง Label สำหรับแนะนำ
label_name = tk.Label(window, text="ชื่อ:")
label_name.grid(row=0, column=0)

label_grade = tk.Label(window, text="ชั้น:")
label_grade.grid(row=1, column=0)

label_student_id = tk.Label(window, text="เลขที่:")
label_student_id.grid(row=2, column=0)

# ช่องกรอกข้อมูล (Entry)
entry_name = tk.Entry(window)
entry_name.grid(row=0, column=1)

entry_grade = tk.Entry(window)
entry_grade.grid(row=1, column=1)

entry_student_id = tk.Entry(window)
entry_student_id.grid(row=2, column=1)

# ปุ่มเมื่อกดจะทำการแสดงผล
button_show = tk.Button(window, text="แสดงผล", command=show_details)
button_show.grid(row=3, columnspan=2)

# Label สำหรับแสดงผล
label_result = tk.Label(window, text="", font=("Arial", 12))
label_result.grid(row=4, columnspan=2)

# เริ่มต้นโปรแกรม
window.mainloop()
