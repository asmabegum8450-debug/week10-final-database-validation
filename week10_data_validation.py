
import pandas as pd

# Load sample datasets
students = pd.read_csv("students_sample_v2.csv")
tutors = pd.read_csv("tutors_sample_v2 (1).csv")
subjects = pd.read_csv("subjects_sample_v2 (1).csv")
sessions = pd.read_csv("sessions_sample_v2.csv")
attendance = pd.read_csv("attendance_sample_v2.csv")

print("Week 10: Final Database Validation")

# Check duplicate primary keys
print("Duplicate students:",
      students["Student_ID"].duplicated().sum())

print("Duplicate tutors:",
      tutors["Tutor_ID"].duplicated().sum())

print("Duplicate subjects:",
      subjects["Subject_ID"].duplicated().sum())

print("Duplicate sessions:",
      sessions["Session_ID"].duplicated().sum())

# Check duplicate attendance records
print("Duplicate attendance:",
      attendance.duplicated(
          subset=["Session_ID", "Student_ID"]
      ).sum())

# Validate attendance status
valid_statuses = ["Present", "Absent"]

invalid_status = attendance[
    ~attendance["Status"].isin(valid_statuses)
]

print("Invalid attendance statuses:",
      len(invalid_status))

print("Validation completed.")
