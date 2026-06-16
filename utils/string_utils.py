def normalize_student_names(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for record in records:
        words = record["name"].split()
        cleaned_name = " ".join(words).title()
        record["name"] = cleaned_name
        print(f"{record['student_id']}: {record['name']}")
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")