age = int(input("nhập tuổi bệnh nhân: "))
huyet_ap = int(input("nhập huyết áp tâm thu: "))
duong_huyet = int(input("nhập đường huyết: "))

if age < 0 or huyet_ap < 0 or duong_huyet < 0:
    print("dữ liệu nhập vào không hợp lệ")

elif age < 75 and huyet_ap >= 90 and huyet_ap <= 140 and duong_huyet < 150:
    print("đủ điều kiện phẫu thuật")

else:
    print("từ chối phẫu thuật")