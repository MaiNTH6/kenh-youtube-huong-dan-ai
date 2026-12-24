import openpyxl,datetime as d,sys
w=openpyxl.Workbook();s=w.active;s.title="DuLieu"
s.append(["Ngày","Nhân viên","Khu vực","Doanh thu","Hoa hồng"])
R=[((2026,12,2),"Lan","Hà Nội",12000000),((2026,12,3),"Minh","Đà Nẵng",8500000),((2026,12,5),"Lan","Hà Nội",15000000),((2026,11,28),"Lan","Hà Nội",9000000),((2026,12,8),"Hùng","Hà Nội",7000000),((2026,12,10),"Lan","Đà Nẵng",6000000)]
for i,(a,b,c,e) in enumerate(R,2):
    s.append([d.date(*a),b,c,e,f"=IF(D{i}>=10000000,D{i}*5%,D{i}*3%)"])
    s[f"A{i}"].number_format="dd/mm/yyyy";s[f"D{i}"].number_format=s[f"E{i}"].number_format="#,##0"
s["G1"]="Lan - Hà Nội - 12/2026";s["G2"]='=SUMIFS(D2:D7,B2:B7,"Lan",C2:C7,"Hà Nội",A2:A7,">="&DATE(2026,12,1),A2:A7,"<"&DATE(2027,1,1))'
s["G4"]="Thử mốc 10 triệu";s["G5"]=10000000;s["G6"]="=IF(G5>=10000000,G5*5%,G5*3%)"
for c in"G2","G5","G6":s[c].number_format="#,##0"
for c,x in zip("ABCDEG",(14,14,14,16,14,28)):s.column_dimensions[c].width=x
w.save("du-lieu-mau.xlsx")
