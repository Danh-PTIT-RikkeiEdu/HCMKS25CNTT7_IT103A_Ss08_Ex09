"""Chương trình menu dòng lệnh báo cáo ca trụ bơm Petrolimex. Chạy: python main.py"""
from nhat_ky_bom import FUELS, make_log, liters_text, parse_liters, record, report_fast, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PETROLIMEX - BÁO CÁO CA TRỤ BƠM =====")
    print("1. Xem nhật ký bơm")
    print("2. Ghi lần bơm")
    print("3. Báo cáo ca")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    log = make_log()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                current = log.head
                if current is None:
                    print("Nhật ký đang trống.")
                while current is not None:
                    code = current.value[0]
                    fuel = current.value[1]
                    dl = current.value[2]
                    print(f"{code} | {fuel} | {liters_text(dl)} lít")
                    current = current.next
            case "2":
                fuel_text = input("Nhiên liệu (RON95, E5, DO): ")
                liters = input("Số lít: ")
                try:
                    item = record(log, fuel_text, liters)
                    print(f"Đã ghi {item[0]}: {item[1]} {liters_text(item[2])} lít.")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "3":
                threshold_text = input("Ngưỡng (lít): ")
                try:
                    threshold = parse_liters(threshold_text)
                    res = report_fast(log, threshold)
                    totals = res[0]
                    largest = res[1]
                    over = res[2]
                    print(f"RON95: {liters_text(totals[0])} lít | E5: {liters_text(totals[1])} lít | DO: {liters_text(totals[2])} lít")
                    if largest is None:
                        print("Lần bơm nhiều nhất: (không có)")
                    else:
                        print("Lần bơm nhiều nhất:", largest)
                    if len(over) == 0:
                        print(f"Từ {liters_text(threshold)} lít trở lên: (không có)")
                    else:
                        print(f"Từ {liters_text(threshold)} lít trở lên:", ", ".join(over))
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "4":
                rows = benchmark(SIZES)
                print("n | bản cũ (ms) | bản mới (ms)")
                for i in range(len(rows)):
                    n = rows[i][0]
                    ms1 = round(rows[i][1], 1)
                    ms2 = round(rows[i][2], 1)
                    print(f"{n} | {ms1} | {ms2}")
            case "5":
                print("Đã chốt ca. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
