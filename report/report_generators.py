import datetime
import colorama
from utils.score_utils import calculate_average, classify_student

colorama.init(autoreset=True)

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    
    for index, record in enumerate(records, 1):
        avg = calculate_average(record["scores"])
        classification = classify_student(avg)
        
        # Dùng vòng lặp for cơ bản để gom các điểm số hợp lệ thành chuỗi
        valid_scores_list = []
        for s in record["scores"]:
            if isinstance(s, (int, float)):
                valid_scores_list.append(str(s))
        scores_str = ", ".join(valid_scores_list)
        
        print(f"{index}. [{record['student_id']}] {record['name']:<15} | Điểm: [{scores_str}] | ĐTB: {avg:.2f} - {classification}")
        
    print("-" * 33)

def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    total_students = len(records)
    passed_students = 0
    failed_students = 0
    
    for record in records:
        avg = calculate_average(record["scores"])
        if avg >= 5.0:
            passed_students += 1
        else:
            failed_students += 1
            
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {failed_students}")
    
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Sử dụng cách mở file và đóng file thủ công (không dùng with)
    f = open("learning_report.txt", "w", encoding="utf-8")
    f.write("===== BÁO CÁO HỌC TẬP RIKKEI ACADEMY =====\n")
    f.write(f"Thời gian tạo báo cáo: {current_time}\n")
    f.write("-" * 42 + "\n")
    f.write(f"Tổng số sinh viên: {total_students}\n")
    f.write(f"Số sinh viên đạt yêu cầu (ĐTB >= 5.0): {passed_students}\n")
    f.write(f"Số sinh viên cần cải thiện (ĐTB < 5.0): {failed_students}\n")
    f.write("==========================================\n")
    f.close()
    
    print(colorama.Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt")