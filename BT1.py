branch_count = int(input("Nhập sổ lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1, branch_count + 1):
    print("chi nhanh", branch)
    
    for month in range(1, month_count + 1):
        revenue = int(input(f"tháng {month} :"))
        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} trieu đồng\n"

print(result)