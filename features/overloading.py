def _select_account(accounts, exclude=None):
    """Hiển thị danh sách và cho chọn tài khoản đối ứng."""
    choices = [a for a in accounts if a is not exclude]
    if not choices:
        print("Không có tài khoản nào khác trong hệ thống.")
        return None
    print("\nDanh sách tài khoản:")
    for i, acc in enumerate(choices, 1):
        print(f"  {i}. {acc.account_number} ({acc.owner_name} - Số dư: {acc.balance:,.0f} VND)")
    try:
        idx = int(input("Chọn tài khoản (số thứ tự): ")) - 1
        if 0 <= idx < len(choices):
            return choices[idx]
        print("Lựa chọn không hợp lệ.")
    except ValueError:
        print("Vui lòng nhập số.")
    return None


def menu_overloading(accounts, current_account):
    """Chức năng 5: Gộp tài khoản & So sánh (Operator Overloading)."""
    if current_account is None:
        print("Chưa có tài khoản.")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
    print(f"Tài khoản hiện tại (A): {current_account.owner_name} (Số dư: {current_account.balance:,.0f} VND)")

    other = _select_account(accounts, exclude=current_account)
    if other is None:
        return

    # Bẫy 3 đã được xử lý trong __add__ và __lt__ bằng isinstance check
    total = current_account + other
    is_less = current_account < other

    print(f"\n[Kết quả So sánh (__lt__)]: Số dư tài khoản A "
          f"{'NHỎ HƠN' if is_less else 'KHÔNG NHỎ HƠN'} số dư tài khoản B.")
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền của cả 2 tài khoản là: {total:,.0f} VND.")