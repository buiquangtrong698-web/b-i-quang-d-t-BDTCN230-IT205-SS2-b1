nhiptim = int(input("nhap nhip tim : "))

if nhiptim < 60 :
    print("xanh dương - nhip tim cham kiem tra them ")
elif nhiptim >= 60 and nhiptim <= 100:
    print("xanh la - nhip tim on dinh cho theo thu tu ")
elif nhiptim > 100 and nhiptim <= 120 :
    print("vang - nhip tim bat thuong can theo doi ")
else :
    print("do - nguy kick can cap cuu ngay ")
    