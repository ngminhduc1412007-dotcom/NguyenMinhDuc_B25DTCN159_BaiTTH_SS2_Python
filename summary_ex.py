print("--- NHẬP THÔNG TIN CỦA BỆNH NHÂN ---")
full_name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_fee = float(input("Nhập chi phí khám: "))

if not full_name:
    print("LỖI: Tên bệnh nhân không hợp lệ!")
elif birth_year < 1900 or birth_year > 2026:
    print("LỖI: Năm sinh không hợp lệ!")
elif sick_days < 0:
    print("LỖI: Số ngày bị bệnh không hợp lệ!")
elif temperature < 30 or temperature > 45:
    print("LỖI: Nhiệt độ không hợp lệ!")
elif medical_fee <= 0:
    print("LỖI: Chi phí khám không hợp lệ!")
else:
    age = 2026 - birth_year
    total_cost = medical_fee + medical_fee * 0.1

    if temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif temperature > 38:
        health_status = "Sốt cao"
    elif temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"

    if health_status == "Nguy hiểm":
        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    cost_level = "Cao" if total_cost > 500000 else "Thấp"

    print("--- KẾT QUẢ ---")
    print(f"Tên: {full_name}")
    print(f"Tuổi: {age}")
    print(f"Nhiệt độ: {temperature} °C")
    print(f"Số ngày bệnh: {sick_days}")
    print(f"Tình trạng: {health_status}")
    print(f"Mức độ ưu tiên: {priority}")
    print(f"Tổng chi phí: {total_cost} VND")
    print(f"Mức chi phí: {cost_level}")