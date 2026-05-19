'''
1.Phân tích & đề xuất giải pháp
    1.1. Phân tích Input/Output: 
        input: tuổi (int), huyết tâm thu (int), đường huyết (int)
        output: thông báo đủ/ ko đủ điều kiện, dữ liệu không hợp lệ
    1.2. Đề xuất 2 giải pháp
        Giải pháp 1: Gộp điều kiện (Flat Logic)
            ngắn gọn nhưng khó thực thi nếu điêu kiện phức tạp, khó phân loại mỗi chi tiết, khả năng mở rộng kém
        Giải pháp 2: Điều kiện lồng nhau (Nested If)
            code dài nhưng rõ ràng từng bước, dễ dò lỗi, khả năng mwor rộng tốt
    1.3. Chốt giải pháp
        chọn giải pháp 2
        vì: 
            Hệ Thống Sàng Lọc Điều Kiện Phẫu Thuật cần thông tin rõ ràng, kiểm tra từng bước 
            có thể triển khai mở rộng thêm các chỉ số khác
            dễ xác định lỗi sai nếu xảy ra sự cố
            trạnh rối logic khi thêm điều kiện
            dễ bào trì và sửa lỗi
'''
# 2. Triển khai code
age = int(input("Nhập tuổi bệnh nhân: "))
Systolic_Blood_Pressure = int(input("Nhập huyết áp tâm thu: "))
Blood_Sugar = int(input("Nhập đường huyết: "))

# kiểm tra bãy dữ liệu
if age < 0 or Systolic_Blood_Pressure < 0 or Blood_Sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    # kiểm tra đk phẫu thuật
    if age < 75:
        if 90 <= Systolic_Blood_Pressure <= 140:
            if Blood_Sugar < 150:
                print("Đủ điều kiện phẫu thuật")
            else:
                print("Từ chối phẫu thuật")
        else:
            print("Từ chối phẫu thuật")
    else:
        print("Từ chối phẫu thuật")