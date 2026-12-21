"""Chương trình menu dòng lệnh lịch hẹn khám Vinmec. Chạy: python main.py"""
from lich_hen import make_schedule, switch, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Xem lịch hẹn")
    print("2. Thêm lịch hẹn")
    print("3. Gọi bệnh nhân tiếp theo")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    schedule = make_schedule()
    current_solution = "2"

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                items = schedule.snapshot()

                if len(items) == 0:
                    print("Không còn lịch hẹn")
                else:
                    for i in range(len(items)):
                        time_text, code = items[i]
                        print(f"{i + 1}. {time_text} | {code}")

            case "2":
                code = input("Mã hẹn: ")
                time_text = input("Giờ khám (HH:MM): ")

                try:
                    position = schedule.add(code, time_text)
                    print(f"Đã thêm, đứng thứ {position} trong lịch")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                try:
                    time_text, code = schedule.pop_next()
                    print(f"Mời bệnh nhân {code} (hẹn {time_text})")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                which = input("Chọn giải pháp (1 hoặc 2): ").strip()

                try:
                    schedule = switch(schedule, which)
                    current_solution = which
                    print(f"Đang dùng giải pháp {current_solution}")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

                rows = benchmark((100, 200, 400))

                for n, time_v1, time_v2 in rows:
                    print(f"{n} | {time_v1:.1f} | {time_v2:.1f}")

            case "6":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
