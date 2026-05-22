

# Input:
# - menu_choice: lua chon menu, kieu int
# - branch_amount: so luong chi nhanh, kieu int
# - class_amount: so luong lop hoc cua chi nhanh, kieu int
# - student_amount: so hoc vien cua tung lop, kieu int

# Output:
# - Tong hoc vien tung chi nhanh
# - Chi nhanh co tong hoc vien cao nhat
# - Danh sach lop co si so duoi 10
# - Thong bao neu khong co lop nao duoi 10
# - Huong dan su dung
# - Thong bao thoat chuong trinh


# De xuat giai phap

# - Dung while de tao menu lap lai
# - Dung if elif else xu ly menu
# - Dung nested loop de duyet chi nhanh va lop hoc
# - Dung bien tich luy tinh tong hoc vien
# - Dung continue khi du lieu khong hop le
# - Dung danh sach de luu lop duoi 10 hoc vien


# Thiet ke thuat toan

# - Lap menu
#
# - Neu chon 1:
#     + Nhap so chi nhanh
#
#     + Lap qua tung chi nhanh
#
#         -> Nhap so lop
#
#         -> Lap qua tung lop
#
#             + Nhap so hoc vien
#
#             + Neu am:
#                 thong bao loi
#                 nhap lai
#
#             + Cong tong hoc vien
#
#             + Neu < 10:
#                 luu vao danh sach
#
#         -> In tong hoc vien chi nhanh
#
#     + In chi nhanh dong hoc vien nhat
#
#     + In danh sach lop duoi 10
#
# - Neu chon 2:
#     + In huong dan
#
# - Neu chon 3:
#     + Thoat chuong trinh
#
# - Neu lua chon sai:
#     + Bao loi
#     + Quay lai menu


while True:

    print("\nMENU")
    print("1. Nhap du lieu va xem bao cao")
    print("2. Huong dan su dung")
    print("3. Thoat chuong trinh")

    menu_choice = int(
        input("Nhap lua chon cua ban: ")
    )

    if menu_choice == 1:

        branch_amount = int(
            input("Nhap so luong chi nhanh: ")
        )

        max_students = 0
        best_branch = 0

        low_student_classes = []

        for branch in range(1, branch_amount + 1):

            print(f"\nChi nhanh {branch}")

            class_amount = int(
                input("Nhap so luong lop hoc: ")
            )

            total_students = 0

            for classroom in range(1, class_amount + 1):

                while True:

                    student_amount = int(
                        input(
                            f"Nhap so hoc vien lop {classroom}: "
                        )
                    )

                    if student_amount < 0:

                        print(
                            "So hoc vien khong hop le"
                        )

                    else:

                        break


                total_students += student_amount


                if student_amount < 10:

                    low_student_classes.append(
                        f"Chi nhanh {branch} - Lop {classroom}"
                    )


            print(
                "Tong hoc vien chi nhanh",
                branch,
                ":",
                total_students
            )


            if total_students > max_students:

                max_students = total_students
                best_branch = branch


        print("\nCHI NHANH CO NHIEU HOC VIEN NHAT")

        print(
            "Chi nhanh",
            best_branch,
            "-",
            max_students,
            "hoc vien"
        )


        print("\nDANH SACH LOP DUOI 10 HOC VIEN")

        if len(low_student_classes) == 0:

            print(
                "Khong co lop nao duoi 10 hoc vien"
            )

        else:

            for classroom in low_student_classes:

                print(classroom)


    elif menu_choice == 2:

        print("\nHUONG DAN SU DUNG")

        print(
            "- Chon chuc nang bang cach nhap so"
        )

        print(
            "- Nhap so hoc vien >= 0"
        )

        print(
            "- He thong tu dong thong ke hoc vien"
        )

        print(
            "- Lop duoi 10 hoc vien se duoc canh bao"
        )


    elif menu_choice == 3:

        print("Thoat chuong trinh")

        break


    else:

        print("Lua chon khong hop le")