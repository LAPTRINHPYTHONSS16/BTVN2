# Danh sách thuốc ngày hôm qua (Giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    # 1. Tạo bản sao độc lập để không ảnh hưởng dữ liệu gốc
    new_prescription = old_prescription.copy()
    
    # 2. Cập nhật tên thuốc tại vị trí index 0
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # 3. Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    
    return new_prescription

# Thực thi
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)