total_revenue = 0
count_day = 0

for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    
    total_revenue += revenue

    if total_revenue >= 5000000:
        count_day += 1

avg_revenue = total_revenue / 7

print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {avg_revenue} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {count_day} ngày")