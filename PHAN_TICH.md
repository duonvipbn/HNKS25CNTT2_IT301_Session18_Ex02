# Bài 2 — Pharmacity: quản lý lô theo hạn dùng

## Thiết kế vào/ra

Dữ liệu là danh sách các lô dạng `[mã_lô, tên_thuốc, hạn_dùng]`.

| Chức năng | Input | Output và tác động |
|---|---|---|
| Xem theo hạn dùng | Không cần input | In bản sao các lô theo hạn tăng dần; nếu cùng hạn thì mã tăng dần. Kho gốc không đổi. |
| Nhập lô mới | Mã, tên thuốc, ngày `YYYY-MM-DD` | Chuẩn hóa mã thành chữ hoa, bỏ khoảng trắng đầu/cuối; tên và ngày được bỏ khoảng trắng đầu/cuối. Thêm vào cuối kho và in mã đã nhập. Dữ liệu sai báo `Lỗi: ...`, kho không đổi. |
| Xuất lô bán trước | Không cần input | Lấy lô có hạn sớm nhất ra khỏi kho, in thông tin lô. Kho rỗng báo `Lỗi: Kho trống`. |
| Xem lô hết hạn | Ngày kiểm tra hợp lệ | In các lô có hạn **nhỏ hơn** ngày kiểm tra, theo hạn tăng dần; bằng ngày chưa hết hạn. Không có kết quả thì in `Không có lô hết hạn`. |
| Thoát | Không cần input | In số lô còn trong kho và kết thúc. |

Ngày được kiểm tra theo định dạng chính xác bốn chữ số năm, hai chữ số tháng, hai chữ số ngày; năm 2020–2040, tháng 01–12, ngày 01–31. Ví dụ `2027-1-10`, `10/01/2027`, tháng 13, ngày 32, năm 2019, chữ và chuỗi rỗng đều báo `Ngày phải có dạng YYYY-MM-DD hợp lệ`. Mã rỗng báo `Mã lô không được để trống`; mã trùng sau chuẩn hóa báo `Mã lô đã có: <mã>`; tên trống báo `Tên thuốc không được để trống`. Lỗi không thêm lô. Các lỗi được bắt trong menu, nên có thể tiếp tục thao tác.

## Vì sao dùng chuỗi ngày ISO

Với dạng `YYYY-MM-DD`, các phần được xếp từ lớn đến nhỏ: năm, tháng, ngày. Vì mỗi phần có độ dài cố định và có số 0 ở đầu, thứ tự từ điển trùng với thứ tự thời gian. Ví dụ `2026-12-01 < 2027-03-15`, đúng như lịch.

Với `DD/MM/YYYY`, chuỗi so sánh từ ngày trước nên không thể so ngày theo lịch. Chẳng hạn `"01/12/2026" < "15/03/2027"` khi so chuỗi chỉ vì `01 < 15`, nhưng trường hợp này tình cờ cũng đúng; ví dụ phản chứng là `15/03/2027` và `01/12/2026`: so từ điển cho `"01/12/2026"` đứng trước, trong khi ngày 01/12/2026 thực sự sớm hơn 15/03/2027. Nguy hiểm hơn, `15/03/2026` đứng sau `01/12/2026` khi so chuỗi, dù ngày 15/03/2026 sớm hơn 01/12/2026. Vì vậy phải chuẩn hóa sang ISO trước khi so sánh.

## Luồng chương trình

```text
Khởi tạo kho mẫu
Lặp:
  In menu và đọc lựa chọn
  1: tạo bản sao, Insertion sort, in danh sách
  2: đọc mã/tên/ngày; kiểm tra; thêm hoặc in Lỗi
  3: tìm lô nhỏ nhất theo (hạn, mã), lấy khỏi kho hoặc in Lỗi
  4: đọc ngày; kiểm tra; lọc hạn < ngày; Insertion sort; in kết quả
  5: in số lô còn lại và dừng
  Khác: in lựa chọn không hợp lệ và lặp lại
```

## Insertion sort

Khóa so sánh là `(hạn_dùng, mã_lô)`. Chép danh sách trước khi xếp; với mỗi lô từ vị trí 1, giữ lô đó làm `current`, dịch các lô có khóa lớn hơn một ô sang phải rồi đặt `current` vào khoảng trống.

```text
ordered = bản sao của lots
với i từ 1 đến n-1:
  current = ordered[i]
  j = i-1
  khi j >= 0 và khóa(ordered[j]) > khóa(current):
    ordered[j+1] = ordered[j]
    j = j-1
  ordered[j+1] = current
trả ordered
```

```text
 Bắt đầu
    |
 Sao chép danh sách; i = 1
    |
   i < n? --không--> Trả danh sách mới --> Kết thúc
    |
   có
    v
 Giữ phần tử i; j = i-1
    |
 j >= 0 và khóa[j] > khóa[current]?
    | có                    | không
    v                       v
 Dịch phần tử; j--       Đặt current tại j+1
    |                       |
    +---- kiểm tra lại      i++; quay lại i < n
```

Chạy tay trên dữ liệu mẫu:

```text
Ban đầu: L01, L02, L03, L04
Chèn L02: L02, L01, L03, L04
Chèn L03: L02, L03, L01, L04
Chèn L04: L04, L02, L03, L01
Kết quả:  L04, L02, L03, L01
```

Số phép so sánh khóa (mỗi kiểm tra giữa hai lô tính một lần; không tính kiểm tra chỉ số):

| Trường hợp | Số so sánh |
|---|---:|
| Danh sách đã tăng dần, `n` lô | `n - 1` |
| 3.001 lô gần xếp: 3.000 lô tăng dần, thêm lô đầu kỳ hạn vào cuối, cùng ngày với lô đầu và có mã lớn hơn | 5.999 |
| Danh sách xếp ngược, `n` lô | `n(n - 1) / 2` (3.001 lô: 4.501.500) |

Insertion sort mất `O(n)` khi đã xếp, `O(n + d)` theo số dịch chuyển `d` khi gần xếp, và `O(n²)` khi xếp ngược. Danh sách được chép nên chức năng xem không làm đổi kho.
