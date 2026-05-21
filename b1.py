# yêu cầu nghiệp vụ duyệt từ chi nhánh đến tháng nhưng logic từ tháng -> chi nhánh( sai logic)
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
revenues = []
for branch in range(1, branch_count + 1):

    branch_revenues = []

    print(f"\n=== Chi nhánh {branch} ===")

    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        branch_revenues.append(revenue)

    revenues.append(branch_revenues)
print("\n-------------- Kết quả --------------")

for branch in range(1, branch_count + 1):

    for month in range(1, month_count + 1):

        print(
            f"Chi nhánh {branch}, tháng {month}: "
            f"{revenues[branch - 1][month - 1]} triệu đồng"
        )
