from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def display_records(records):
    """Hiển thị danh sách hồ sơ"""

    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN ------------------------")

    for i in range(len(records)):
        data = records[i].split("-")

        print(
            f"{i+1}. [{data[0]}] {data[1]} | "
            f"Năm sinh: {data[2]} | "
            f"Chẩn đoán: {data[3]}"
        )

    print("----------------------------------------------")


def find_patient_index(records, patient_id):
    """Tìm index bệnh nhân"""

    patient_id = patient_id.strip().upper()

    for i in range(len(records)):
        if records[i].startswith(patient_id + "-"):
            return i

    return -1


def add_patient(records):
    """Thêm bệnh nhân"""

    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    name = name.replace("-", " ")

    current_year = datetime.now().year

    while True:

        birth = input("Nhập năm sinh: ").strip()

        if birth.isdigit():

            year = int(birth)

            if 1900 <= year <= current_year:
                break

        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    disease = input("Nhập chẩn đoán: ").strip().capitalize()

    disease = disease.replace("-", " ")

    record = "-".join([patient_id, name, birth, disease])

    records.append(record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print(record)


def update_diagnosis(records):
    """Cập nhật chẩn đoán"""

    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    data = records[index].split("-")

    print()
    print("Tìm thấy bệnh nhân:", data[1])
    print("Chẩn đoán hiện tại:", data[3])

    disease = input("Nhập chẩn đoán mới: ")

    disease = disease.strip().replace("-", " ").capitalize()

    data[3] = disease

    records[index] = "-".join(data)

    print("\nCập nhật chẩn đoán thành công!")
    print(records[index])


def generate_age_report(records):
    """Báo cáo độ tuổi"""

    current_year = datetime.now().year

    child = 0
    adult = 0
    old = 0

    for record in records:

        data = record.split("-")

        age = current_year - int(data[2])

        if age < 16:
            child += 1

        elif age <= 60:
            adult += 1

        else:
            old += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    print("Trẻ em:", child, "bệnh nhân")
    print("Trưởng thành:", adult, "bệnh nhân")
    print("Người cao tuổi:", old, "bệnh nhân")

    print("--------------------------------------")


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")

    choice = input("Chọn chức năng (1-5): ")

    match choice:

        case "1":
            display_records(patient_records)

        case "2":
            add_patient(patient_records)

        case "3":
            update_diagnosis(patient_records)

        case "4":
            generate_age_report(patient_records)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")