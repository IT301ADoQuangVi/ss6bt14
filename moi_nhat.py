"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """Tạo list mới bằng cách chèn từng sự kiện vào đầu; O(n^2) thời gian, O(n) bộ nhớ phụ."""
    result = []
    for event in events:
        result.insert(0, event)
    return result


def latest_first_v2(events):
    """Sao chép rồi hoán đổi hai đầu bằng hai con trỏ; O(n) thời gian, O(n) bộ nhớ phụ."""
    result = []
    for event in events:
        result.append(event)

    left = 0
    right = len(result) - 1
    while left < right:
        result[left], result[right] = result[right], result[left]
        left += 1
        right -= 1

    return result


def recent_message(events, k):
    """Đảo riêng tối đa k sự kiện cuối bằng hai con trỏ; O(min(n, k)) thời gian và bộ nhớ."""
    if k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."

    if not events:
        return "Chưa có hoạt động nào."

    count = min(k, len(events))
    result = []
    start = len(events) - count
    for index in range(start, len(events)):
        result.append(events[index])

    left = 0
    right = len(result) - 1
    while left < right:
        result[left], result[right] = result[right], result[left]
        left += 1
        right -= 1

    return f"{count} hoạt động gần nhất: {', '.join(result)}"


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])
