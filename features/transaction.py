def _input_amount(prompt):
    """Nhận số tiền từ người dùng, xử lý lỗi kiểu dữ liệu."""
    raw = input(prompt).replace(",", "").replace(".", "")
    try:
        amount = float(raw)
        if amount <= 0:
            raise ValueError
        return amount
    except ValueError:
        raise ValueError("Số tiền không hợp lệ. Vui lòng nhập số dương.")


def menu_transaction(current_account):
    """Chức năng 3: Nạp / Rút tiền (Đa hình)."""
    if current_account is None:
        print("Chưa có tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    choice = input("Chọn giao dịch (1-2): ").strip()

    try:
        if choice == "1":
            amount = _input_amount("Nhập số tiền nạp: ")
            current_account.deposit(amount)
        elif choice == "2":
            amount = _input_amount("Nhập số tiền cần rút: ")
            current_account.withdraw(amount)
        else:
            print("Lựa chọn không hợp lệ.")
    except ValueError as e:
        print(f"Giao dịch thất bại: {e}")