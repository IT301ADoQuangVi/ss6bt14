# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Xử lý trường hợp đặc biệt |
|---|---|---|---|
| `latest_first_v1(events)` | `events`: list các sự kiện, thứ tự từ cũ đến mới | Một list mới chứa toàn bộ sự kiện theo thứ tự mới đến cũ | List rỗng trả `[]`; một phần tử trả list mới có phần tử đó; không thay đổi `events`; phần tử trùng tên vẫn được giữ nguyên số lượng |
| `latest_first_v2(events)` | `events`: list các sự kiện, thứ tự từ cũ đến mới | Cùng kết quả với v1 nhưng dùng cách sao chép rồi hoán đổi hai đầu | Xử lý list rỗng và một phần tử; luôn trả list mới; không thay đổi `events`; giữ đủ phần tử trùng tên |
| `recent_message(events, k)` | `events`: list sự kiện; `k`: số nguyên dương cần hiển thị | Chuỗi `k thực tế hoạt động gần nhất: sự kiện mới nhất, ...`; nếu `k` lớn hơn độ dài list thì dùng toàn bộ số sự kiện thực tế | `k <= 0`: trả `Số sự kiện cần hiện phải lớn hơn 0.`; list rỗng với `k > 0`: trả `Chưa có hoạt động nào.`; không sửa list gốc |

## 2. Giải pháp 1: Chèn từng phần tử vào đầu list

**Ý tưởng:** Duyệt lần lượt nhật ký từ cũ đến mới. Mỗi sự kiện được chèn vào vị trí 0 của list kết quả, nên sự kiện mới hơn luôn đứng trước các sự kiện đã xử lý. `insert(0, ...)` phải dịch chuyển toàn bộ phần tử đang có sang phải.

**Minh họa:** Với nhật ký `['Đặt GrabBike', 'Thanh toán 25.000đ', 'Đánh giá 5 sao', 'Đặt GrabFood', 'Nhận ưu đãi']`, lần lượt chèn từng sự kiện vào đầu sẽ thu được `['Nhận ưu đãi', 'Đặt GrabFood', 'Đánh giá 5 sao', 'Thanh toán 25.000đ', 'Đặt GrabBike']`.

**Mã giả:**

```text
result = list rỗng
FOR mỗi event trong events:
    chèn event vào vị trí đầu của result
RETURN result
```

**Phân tích:** Với n sự kiện, số tham chiếu phải dịch là `0 + 1 + ... + (n - 1) = n(n - 1)/2`, do đó thời gian O(n²). List kết quả chứa n tham chiếu nên bộ nhớ phụ O(n).

## 3. Giải pháp 2: Sao chép rồi hoán đổi hai đầu

**Ý tưởng:** Tạo list mới bằng cách append lần lượt toàn bộ sự kiện, thao tác này không làm dịch chuyển các phần tử cũ. Sau đó dùng hai con trỏ ở đầu và cuối list, hoán đổi hai phần tử rồi tiến dần vào giữa.

**Minh họa:** Sao chép nhật ký vào list mới, sau đó hoán đổi phần tử đầu `Đặt GrabBike` với phần tử cuối `Nhận ưu đãi`; tiếp tục hoán đổi `Thanh toán 25.000đ` với `Đặt GrabFood`. Kết quả là `['Nhận ưu đãi', 'Đặt GrabFood', 'Đánh giá 5 sao', 'Thanh toán 25.000đ', 'Đặt GrabBike']`.

**Mã giả:**

```text
result = list rỗng
FOR mỗi event trong events:
    append event vào result
left = 0
right = độ dài result - 1
WHILE left < right:
    hoán đổi result[left] và result[right]
    left = left + 1
    right = right - 1
RETURN result
```

**Phân tích:** Sao chép n phần tử và hoán đổi tối đa `floor(n/2)` cặp, nên thời gian O(n). List mới có n tham chiếu nên bộ nhớ phụ O(n). Không có phần tử nào phải dịch chuyển qua nhiều vị trí như giải pháp 1.

## 4. Đo thời gian và số thao tác

Đo bằng `timeit.repeat`, mỗi lần chạy xử lý trọn một list; lấy thời gian nhỏ nhất trong 3 lần đo (`number=1`). Dữ liệu là list chuỗi `SK0 ... SK(n-1)`. Số tham chiếu dịch của v1 là `n(n-1)/2`; v2 append n tham chiếu và không dịch chuyển tham chiếu cũ, đồng thời thực hiện `floor(n/2)` phép hoán đổi.

| Số sự kiện (n) | V1: thời gian (giây) | V2: thời gian (giây) | V1: tham chiếu phải dịch | V2: append / tham chiếu dịch / hoán đổi |
|---:|---:|---:|---:|---:|
| 25.000 | 0,068952 | 0,001285 | 312.487.500 | 25.000 / 0 / 12.500 |
| 50.000 | 0,279326 | 0,002534 | 1.249.975.000 | 50.000 / 0 / 25.000 |
| 100.000 | 1,108441 | 0,005865 | 4.999.950.000 | 100.000 / 0 / 50.000 |

**Môi trường đo:** Python 3.13.5; Linux x86_64; CPU Intel Xeon Platinum 8573C (môi trường chạy benchmark của ChatGPT, 3 CPU khả dụng). Thời gian thực tế trên máy cá nhân có thể khác, nhưng xu hướng tăng theo n và chênh lệch giữa hai thuật toán thể hiện rõ.

## 5. So sánh

| Tiêu chí | Giải pháp 1: chèn đầu | Giải pháp 2: sao chép + hai con trỏ |
|---|---|---|
| Thời gian (Big-O) | O(n²), mỗi lần insert đầu phải dịch các phần tử cũ | O(n), một lượt sao chép và tối đa n/2 lần hoán đổi |
| Bộ nhớ phụ (Big-O) | O(n), tạo list kết quả | O(n), tạo list kết quả |
| Kết quả đo | 0,068952 s; 0,279326 s; 1,108441 s tương ứng 25k, 50k, 100k | 0,001285 s; 0,002534 s; 0,005865 s tương ứng 25k, 50k, 100k |
| Dễ đọc, dễ bảo trì | Rất ngắn và trực quan, nhưng chi phí của insert đầu dễ bị bỏ qua | Dài hơn một chút vì cần hai con trỏ, nhưng từng bước rõ ràng và hiệu năng dự đoán được |
| Phù hợp với bối cảnh | Không phù hợp nhật ký lớn; chi phí tăng nhanh khi số sự kiện tăng | Phù hợp hơn cho nhật ký lớn và yêu cầu trả toàn bộ danh sách đảo chiều |

**Lựa chọn:** Chọn giải pháp 2. Ở 100.000 phần tử, phép đo cho thấy v2 nhanh hơn rõ rệt và chỉ tăng gần tuyến tính theo kích thước dữ liệu. `recent_message` cũng áp dụng cùng cách làm nhưng chỉ sao chép `min(k, len(events))` phần tử cuối rồi hoán đổi hai đầu. Nhờ vậy, khi màn hình chỉ cần 2 sự kiện trong nhật ký 200.000 sự kiện, hàm chỉ xử lý 2 phần tử thay vì đảo toàn bộ nhật ký. Độ phức tạp của `recent_message` là O(min(n, k)) thời gian và bộ nhớ phụ.

## 6. Chạy tay với nhật ký ["A", "B", "C", "D"]

### Giải pháp 1: chèn vào đầu

| Bước | Sự kiện được xử lý | List kết quả sau bước | Tham chiếu phải dịch ở bước này |
|---:|---|---|---:|
| 1 | A | `[A]` | 0 |
| 2 | B | `[B, A]` | 1 |
| 3 | C | `[C, B, A]` | 2 |
| 4 | D | `[D, C, B, A]` | 3 |

Tổng số tham chiếu phải dịch: `0 + 1 + 2 + 3 = 6`.

### Giải pháp 2: append rồi hoán đổi hai đầu

| Bước | Thao tác | List kết quả | Tham chiếu phải dịch |
|---:|---|---|---:|
| 1 | Append A | `[A]` | 0 |
| 2 | Append B | `[A, B]` | 0 |
| 3 | Append C | `[A, B, C]` | 0 |
| 4 | Append D | `[A, B, C, D]` | 0 |
| 5 | Hoán đổi vị trí 0 và 3 | `[D, B, C, A]` | 0 |
| 6 | Hoán đổi vị trí 1 và 2 | `[D, C, B, A]` | 0 |

Tổng số tham chiếu phải dịch: **0**. Có 2 phép hoán đổi; mỗi phép hoán đổi dùng số phép gán tham chiếu hằng số (3 phép gán trong Python).
