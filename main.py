"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")

def main():
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for code, phone, amount in queue.requests:
                print(f"{code} | {phone} | {money(amount)}")

            print(f"Đang chờ: {len(queue.requests)} yêu cầu")

        elif choice == "2":
            phone = input("Số điện thoại: ")
            amount = input("Số tiền: ")

            try:
                request = submit(queue, phone, amount)
                print(f"Đã nhận {request[0]}: {money(request[2])}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            k = input("Số yêu cầu cần xử lý: ")

            try:
                processed = process(queue, k)

                for code, phone, amount in processed:
                    print(f"Đã xử lý {code}: {money(amount)}")

            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            results = bench_drain(SIZES)

            print("\nn | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")

            for n, list_ms, linked_ms, deque_ms in results:
                print(
                    f"{n} | {list_ms:.3f} | "
                    f"{linked_ms:.3f} | {deque_ms:.3f}"
                )

            list_size, deque_size = memory_report(80000)

            print("\nBộ nhớ với 80000 phần tử:")
            print(f"list: {list_size} byte")
            print(f"deque: {deque_size} byte")

        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()