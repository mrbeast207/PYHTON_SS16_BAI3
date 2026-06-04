def validate_gender(gender_input):
    clean_gender = gender_input.strip().lower()
    return clean_gender in ["nam", "nu"]


def find_patient_index(patient_list, patient_id):
    target_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0].strip().upper() == target_id:
            return index
    return -1


def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    
    for i, patient in enumerate(patient_list, start=1):
        print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")


def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    patient_id = input("Nhập mã bệnh nhân: ")
    if not patient_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
    
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
        
    name = input("Nhập tên bệnh nhân: ")
    if not name.strip():
        print("Tên bệnh nhân không được để trống!")
        return
        
    gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(gender):
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        gender = input("Nhập giới tính Nam/Nu: ")
        
    diagnosis = input("Nhập chẩn đoán bệnh: ")
    if not diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    final_id = patient_id.strip().upper()
    final_name = " ".join(name.strip().split()).title()
    final_gender = gender.strip().lower().capitalize()
    final_diagnosis = diagnosis.strip().capitalize()
    
    new_patient = [final_id, final_name, final_gender, final_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    if not patient_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(patient_list, patient_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id.strip().upper()}!")
        return
        
    current_patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {current_patient[1]}")
    print(f"Chẩn đoán hiện tại: {current_patient[3]}")
    
    new_diagnosis = input("Nhập chẩn đoán mới: ")
    if not new_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    current_patient[3] = new_diagnosis.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ")
    
    if not keyword.strip():
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    clean_keyword = keyword.strip().lower()
    match_count = 0
    results = []
    
    for patient in patient_list:
        if clean_keyword in patient[3].lower():
            results.append(patient)
            
    if results:
        print("Kết quả tìm kiếm:")
        for idx, patient in enumerate(results, start=1):
            print(f"{idx}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")
            match_count += 1
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {match_count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")


def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()