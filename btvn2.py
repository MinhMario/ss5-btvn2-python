branch_count = int( input( "Nhập sỗ lượng chi nhánh: "))
class_count = int( input( "Nhập sỏ lớp học của moi chi nhanh: "))


for branch in range(1, branch_count + 1):
        print(f"\nChi nhanh {branch}")
        
        total_students = 0
        for classroom in range(1, class_count + 1):
            student_count = int( input(f"Nhap so học vien lop {classroom}: "))
            total_students += student_count

            print(f"Chi nhanh {branch}: {total_students} học viên")