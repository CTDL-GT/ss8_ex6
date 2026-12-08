# Phân tích lỗi tính năng “Phát ngay”

1. **Vì sao số bài tăng sau lần gọi đầu?** Ở cuối hàm cũ, `playlist.add_first(code)` tăng `size` thêm một. Khi tìm thấy bài ở giữa, hàm chỉ nối `prev.next` sang node kế tiếp, nhưng không giảm `size`. Cần giảm `playlist.size` khi gỡ node; sau đó `add_first` tăng lại, nên tổng số bài không đổi.

2. **Gỡ bài cuối và `tail`:** Khi gỡ `ZM004` lần thứ hai, `prev.next = prev.next.next` đặt `prev.next` thành `None`, nhưng `tail` vẫn trỏ tới node `ZM004` đã gỡ. Cần đặt `playlist.tail = prev` ngay khi node bị gỡ chính là `tail`, sau khi nối lại liên kết.

3. **Bài đang ở đầu:** Vòng `while prev.next is not None` chỉ kiểm tra các node bắt đầu từ `head.next`; nó không xét `head`. Khi gọi với `ZM004` đã ở đầu, vòng lặp bỏ qua head, không tìm thấy node cần gỡ, rồi vẫn gọi `add_first("ZM004")`. Vì vậy có hai node mang mã `ZM004`.

4. **Không tìm thấy `ZM999`:** Vòng lặp đi tới node cuối, rồi kết thúc khi `prev.next is None`. Mã cũ không phân biệt trường hợp này với tìm thấy, nên vẫn thêm `ZM999` lên đầu và luôn trả `True`. Cần trả `False` trước khi sửa danh sách nếu không tìm thấy node.

5. **Vì sao `ZM005` không hiện ra?** Sau khi gỡ node cuối, `tail` vẫn trỏ tới node đã gỡ. `add_last("ZM005")` nối `ZM005` sau node cũ đó và chuyển `tail` sang `ZM005`, nhưng node cũ không còn reachable từ `head`; do đó `ZM005` cũng không thể duyệt từ `head`.

6. **Danh sách rỗng:** `prev = playlist.head` gán `None`; điều kiện `prev.next` truy cập thuộc tính `next` của `None` và gây `AttributeError`.

7. **Thứ tự kiểm tra trước khi gỡ:**
   - Danh sách rỗng: trả `False`.
   - Mã bài ở `head`: không thay đổi gì, trả `True`.
   - Tìm từ node thứ hai đến cuối: nếu không tìm thấy, trả `False`; nếu tìm thấy, gỡ node, cập nhật `tail` nếu đó là node cuối, rồi chuyển node lên đầu và trả `True`.

8. **Độ phức tạp:** Thời gian `O(n)` trong trường hợp xấu nhất, do vòng lặp tìm node phải duyệt tối đa toàn bộ danh sách. Các thao tác nối node, cập nhật `head`/`tail`, và điều chỉnh `size` đều `O(1)`.
