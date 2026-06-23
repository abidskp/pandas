import pandas as pd
dfStudents = pd.DataFrame({
    'ID':[101,102,103],
    'Name':["John","Maria","Akash"],
    'Grade':[12,13,14] 
})
dfTeacher = pd.DataFrame({
    'ID': [201,202,203],
    'Name': ["Steve","Thomas","Elon Musk"],
    'Country': ["France","Germany","USA"]
})

dfDepart = pd.DataFrame({
    'DeptId': ["01","02","03"],
    'DeptName': ["IT","Support","AI"],
    'Subject':["Computer","Technical","Artificial Intelligence"]

})
print(dfStudents)
print(dfDepart)
print(dfTeacher)

# with pd.ExcelWriter("Record.xlsx") as writer:
#     dfTeacher.to_excel(writer,sheet_name="Teacher")
#     dfDepart.to_excel(writer,sheet_name="Department")
#     dfStudents.to_excel(writer,sheet_name="Student")

# with pd.ExcelWriter("Record1.xlsx") as writer:
#     dfDepart.to_excel(writer, sheet_name="Department")
#     dfStudents.to_excel(writer,sheet_name="Student")
#     dfTeacher.to_excel(writer,sheet_name="Teacher")

# with pd.ExcelWriter("Record2.xlsx") as writer:
#     dfDepart.to_excel(writer, sheet_name="Department")
#     dfStudents.to_excel(writer,sheet_name="Student")
#     dfTeacher.to_excel(writer,sheet_name="Teacher")

# with pd.ExcelWriter("Record3.xlsx") as writer:
#     dfDepart.to_excel(writer,sheet_name="Department")
#     dfStudents.to_excel(writer,sheet_name="Students")
#     dfTeacher.to_excel(writer,sheet_name="Teacher")

# with pd.ExcelWriter("Record4.xlsx") as writer:
#     dfDepart.to_excel(writer,sheet_name="Department")
#     dfStudents.to_excel(writer, sheet_name="Students")
#     dfTeacher.to_excel(writer,sheet_name="Teacher")

with pd.ExcelWriter("Record4.xlsx") as writer:
    dfDepart.to_excel(writer,sheet_name = "Department")
    dfStudents.to_excel(writer, sheet_name = "Students")
    dfTeacher.to_excel(writer,sheet_name = "Teacher")



