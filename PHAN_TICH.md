# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| **1. Xem hàng đợi** | Không cần nhập (dùng đối tượng `PaymentQueue`) | In từng yêu cầu theo dạng `YCxxxxx \| <sđt> \| <số tiền>đ` và dòng cuối `Đang chờ: <n> yêu cầu` | Hàng đợi trống: không in dòng yêu cầu nào, chỉ in `Đang chờ: 0 yêu cầu` |
| **2. Gửi yêu cầu** | `phone` (`str`), `amount` (`str` / `int`) | `Đã nhận <mã>: <số tiền>đ.` | - SĐT sai (không đủ 10 số, không bắt đầu bằng `0`, có ký tự lạ): `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Tiền sai (không phải số nguyên hoặc ngoài `[1.000, 50.000.000]`): `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| **3. Xử lý yêu cầu** | `k` (`int` > 0) | Lấy `k` phần tử đầu bằng `popleft()` theo thứ tự gửi trước xử lý trước, in từng yêu cầu đã xử lý và số lượng còn lại | - `k` không phải số nguyên dương (âm, `0`, chữ): `Lỗi: Số lượng yêu cầu phải là số nguyên dương`<br>- Hàng đợi trống: `Hàng đợi đang trống.`<br>- `k` lớn hơn số yêu cầu đang chờ: xử lý hết số hiện có, không báo lỗi `IndexError` |
| **4. Đo ba cách cài hàng đợi** | Không cần nhập (tự chạy với `n = 20.000, 40.000, 80.000`) | Bảng thời gian (ms) của `list.pop(0)`, `LinkedQueue`, `deque` và dòng dung lượng bộ nhớ (byte) của `list`, `deque` ở `80.000` phần tử | - Dựng sẵn 3 hàng đợi ngoài phần bấm giờ để chỉ đo đúng thao tác lấy hết.<br>- Bộ nhớ đo trực tiếp bằng `sys.getsizeof()` trên chính máy đang chạy. |
| **5. Thoát** | Lựa chọn menu `5` (`str`) | In `Tạm biệt!` và thoát chương trình | Nhập lựa chọn menu không thuộc `1-5` (ví dụ `0`, `6`, `abc`): `Lỗi: Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5` và in lại menu |

## 2. Luồng chương trình

```text
BẮT ĐẦU
  Khởi tạo hàng đợi mẫu pq = make_queue() (gồm 4 yêu cầu YC00001 -> YC00004)

  LẶP VÔ HẠN:
    In menu chính (1 -> 5)
    choice = input("Chọn chức năng (1-5): ")

    NẾU choice == "1":
      In danh sách yêu cầu trong pq và tổng số yêu cầu đang chờ

    NGƯỢC LẠI NẾU choice == "2":
      Nhập phone, amount
      Kiểm tra phone (10 chữ số, bắt đầu bằng 0) và amount (1.000 -> 50.000.000)
      Nếu hợp lệ: sinh mã YCxxxxx mới, thêm vào cuối deque, in thông báo thành công
      Nếu sai: bắt ValueError và in đúng câu thông báo lỗi của đề

    NGƯỢC LẠI NẾU choice == "3":
      Nhập k
      Nếu k không phải số nguyên dương -> báo lỗi, quay lại menu
      Nếu pq rỗng -> báo "Hàng đợi đang trống.", quay lại menu
      Lặp min(k, len(pq)) lần: gọi popleft() lấy đầu hàng đợi và in ra

    NGƯỢC LẠI NẾU choice == "4":
      Với mỗi n trong [20000, 40000, 80000]:
        Tạo sẵn list, LinkedQueue, deque có n phần tử (NGOÀI khối tính giờ)
        Bấm giờ bằng time.perf_counter() khi lấy hết phần tử của từng cách
        In dòng kết quả (ms, làm tròn 1 chữ số thập phân)
      Tạo list và deque có 80000 phần tử
      Đo bộ nhớ bằng sys.getsizeof() và in ra màn hình

    NGƯỢC LẠI NẾU choice == "5":
      In "Tạm biệt!" và thoát vòng lặp

    NGƯỢC LẠI:
      In thông báo chọn không hợp lệ (1-5)
KẾT THÚC
```

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
| :--- | :---: | :---: |
| list.pop(0) | $O(n)$ | $O(n^2)$ |
| LinkedQueue | $O(1)$ | $O(n)$ |
| deque.popleft | $O(1)$ | $O(n)$ |

Phiên bản Python, máy đo: Python 3.10 (số liệu mẫu theo đề; khi chạy chức năng 4 trên máy cá nhân em sẽ cập nhật lại số thực tế của máy em).

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
| :--- | :---: | :---: | :---: |
| 20.000 | 26.9 | 3.5 | 0.4 |
| 40.000 | 125.0 | 6.9 | 0.8 |
| 80.000 | 517.9 | 14.5 | 1.6 |

**Nhận xét khi `n` tăng gấp đôi:**
* **`list.pop(0)`:** Thời gian tăng khoảng **4 lần** (26.9 -> 125.0 -> 517.9 ms), đúng với độ phức tạp $O(n^2)$.
* **`LinkedQueue`:** Thời gian tăng khoảng **2 lần** (3.5 -> 6.9 -> 14.5 ms), đúng với độ phức tạp $O(n)$.
* **`deque`:** Thời gian tăng đúng **2 lần** (0.4 -> 0.8 -> 1.6 ms), đúng với độ phức tạp $O(n)$.

## 4. Bộ nhớ

Kết quả đo bằng `sys.getsizeof()` với `80.000` phần tử (máy soạn đề):
* **`list`:** `640056` byte
* **`deque`:** `660624` byte

**So sánh:** `deque` tốn hơn `list` khoảng `20568` byte (~20 KB, chênh khoảng 3%), vì `deque` phải lưu thêm các con trỏ liên kết giữa các khối mảng (block) bên trong để hỗ trợ thêm/xóa hai đầu $O(1)$. Dù vậy mức chênh lệch này rất nhỏ và hoàn toàn chấp nhận được. Còn `LinkedQueue` tự cài sẽ tốn bộ nhớ hơn cả hai do mỗi phần tử đều phải bọc trong một đối tượng `Node` riêng.

## 5. Kết luận

* **So sánh `LinkedQueue` tự cài và `collections.deque`:**
  * **Tốc độ:** `deque` nhanh hơn `LinkedQueue` khoảng **9 lần** ở mốc 80.000 phần tử vì `deque` được cài bằng C, không tốn chi phí thông dịch Python và cấp phát `Node` liên tục.
  * **Bộ nhớ:** `deque` tiết kiệm bộ nhớ hơn nhiều so với `LinkedQueue` tự cài (mỗi phần tử không phải mang theo header object và con trỏ `next`).
  * **Công sức bảo trì:** `deque` là thư viện chuẩn của Python, đã được tối ưu và kiểm thử kỹ, ít lỗi hơn so với việc tự cài và tự bảo trì `LinkedQueue`.
* **Lựa chọn cho MoMo:** Nên dùng **`collections.deque`** cho hàng đợi thanh toán giờ cao điểm vì đạt $O(1)$ khi thêm/lấy đầu, tốc độ nhanh nhất trong 3 cách, bộ nhớ chỉ hơn `list` khoảng 3%, dễ code và dễ bảo trì. 