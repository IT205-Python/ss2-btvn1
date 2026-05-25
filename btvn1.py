print("—— EMERGENCY TRIAGE SYSTEM ——")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120: # Nếu heart_rate > 120 sẽ chạy khối lệnh bên trong in ra red
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100: # Nếu heart_rate > 100 sẽ chạy khối lệnh bên trong in ra yellow
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate >= 60 and heart_rate <= 100: # Nếu heart_rate >= 60 và heart_rate <= 100 sẽ chạy khối lệnh bên trong in ra green
    print('Priority: GREEN - Bradycardia. Require ultrasound.')
else: # Nếu heart_rate < 60 sẽ chạy khối lệnh bên trong in ra blue
    print('Priority: BLUE - Seek immediate medical attention.')

print("Triage process completed.")

# Trong đoạn code trên, việc sử dụng điều kiện heart_rate > 100 đầu tiên dẫn đến lỗi logic. Vì nếu heart_rate = 135 điều kiện > 100 đúng và sẽ
# chạy vào khối lệnh đầu tiên và in ra Priority: YELLOW - Abnormal. Monitor closely. Điều đó lại không đúng với thực tế
# Ta cần in ra RED nếu bệnh nhân có nhịp tim > 120 vì vậy ta nên so sánh điều kiện đó đầu tiên để tránh việc vô tình làm sai logic của bài
