def menu_account_info(current_account):
    """Chức năng 2: Xem thông tin tài khoản & MRO."""
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
    print(current_account)