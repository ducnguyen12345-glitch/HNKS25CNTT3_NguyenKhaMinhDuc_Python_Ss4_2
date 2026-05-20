sum = 0
count = 0
for i in range(1, 8):
    revenue = int(input(f'Nhập doanh thu Ngày {i}: '))
    sum += revenue

    if revenue >= 5000000:
        count+=1

average = sum / 7

print('--- Báo cáo doanh thu tuần Rikkei Store ---')
print(f'Tổng doanh thu cả tuần: {sum} VND')
print(f'Doanh thu tb mỗi ngày: {average} VND')
print(f'Số ngày đạt doanh thu mục tiêu(>= 5000000): {count} ngày')
