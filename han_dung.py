"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""

import re


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    date_text = text.strip()
    match = re.fullmatch(r"([0-9]{4})-([0-9]{2})-([0-9]{2})", date_text)
    if match is None:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year, month, day = (int(part) for part in match.groups())
    if not 2020 <= year <= 2040 or not 1 <= month <= 12 or not 1 <= day <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return date_text


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    lot_code = code.strip().upper()
    drug_name = drug.strip()
    expiry_date = check_date(date_text)

    if not lot_code:
        raise ValueError("Mã lô không được để trống")
    if any(lot[0] == lot_code for lot in lots):
        raise ValueError(f"Mã lô đã có: {lot_code}")
    if not drug_name:
        raise ValueError("Tên thuốc không được để trống")

    lots.append([lot_code, drug_name, expiry_date])
    return lot_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    ordered = [lot[:] for lot in lots]
    for index in range(1, len(ordered)):
        current = ordered[index]
        current_key = (current[2], current[0])
        position = index - 1
        while position >= 0 and (ordered[position][2], ordered[position][0]) > current_key:
            ordered[position + 1] = ordered[position]
            position -= 1
        ordered[position + 1] = current
    return ordered


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")

    earliest_index = 0
    for index in range(1, len(lots)):
        if (lots[index][2], lots[index][0]) < (lots[earliest_index][2], lots[earliest_index][0]):
            earliest_index = index
    return lots.pop(earliest_index)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    past_lots = [lot for lot in lots if lot[2] < today]
    return sort_by_expiry(past_lots)
