# 1) Ask the student if they had a medical cause and store the answer in `medical_cause`.
#    (Also clean the input so it becomes either 'Y' or 'N'.)
medical_cause=input("choice Y or N")
if medical_cause== "Y":
        print("student allowed for exam")
else:
    attendance=int(input("what is students attendance percentage"))
    if attendance>=75:
        print("allowed")
    else:
        print("not allowed")

    
    
# 2) If `medical_cause` is 'Y':
#    - Print that the student is allowed to attend the exam.

# 3) Otherwise (medical_cause is 'N'):
#    a) Ask for the student’s attendance percentage and store it in `atten`.
#    b) If `atten` is 75 or more:
#       - Print "Allowed"
#    c) Else:
#       - Print "Not allowed"