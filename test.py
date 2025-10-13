import os
os.makedirs("Data", exist_ok=True)
os.makedirs("Attendance", exist_ok=True)

file_path = os.path.join('Attendance', '1st Sem Attendance.csv')
if not os.path.exists(file_path):
    open(file_path, "w").close()

file_path = os.path.join('Attendance', '2nd Sem Attendance.csv')
if not os.path.exists(file_path):
    open("./Attendance/2nd Sem Attendance.csv", "w").close()

file_path = os.path.join('Attendance', '3rd Sem Attendance.csv')
if not os.path.exists(file_path):
    open(file_path, "w").close()

file_path = os.path.join('Attendance', '4th Sem Attendance.csv')
if not os.path.exists(file_path):
    open("./Attendance/4th Sem Attendance.csv", "w").close()

file_path = os.path.join('Attendance', '5th Sem Attendance.csv')
if not os.path.exists(file_path):
    open("./Attendance/5th Sem Attendance.csv", "w").close()

file_path = os.path.join('Attendance', '6th Sem Attendance.csv')
if not os.path.exists(file_path):
    open("./Attendance/6th Sem Attendance.csv", "w").close()    