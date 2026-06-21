from models import BaseAccount, SavingsAccount, CreditAccount, HybridAccount


def menu_open_account(accounts):
    """Chức năng 1: Mở tài khoản mới."""
    print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
    print("1. Savings Account (Tài khoản Tiết kiệm)")
    print("2. Credit Account (Tài khoản Tín dụng)")
    print("3. Hybrid Account (Tài khoản Đa năng)")

    choice = input("Chọn loại tài khoản (1-3): ").strip()
    if choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ.")
        return None

    acc_number = input("Nhập số tài khoản 10 chữ số: ").strip()
    if not BaseAccount.validate_account_number(acc_number):
        print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        return None

    owner = input("Nhập tên chủ tài khoản: ")

    try:
        if choice == "1":
            try:
                rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
            except ValueError:
                print("Lãi suất không hợp lệ.")
                return None
            acc = SavingsAccount(acc_number, owner, interest_rate=rate)
            print(f"\nMở tài khoản Tiết kiệm thành công!")

        elif choice == "2":
            try:
                raw = input("Nhập hạn mức tín dụng (mặc định 20,000,000): ").replace(",", "") or "20000000"
                limit = float(raw)
            except ValueError:
                print("Hạn mức không hợp lệ.")
                return None
            acc = CreditAccount(acc_number, owner, credit_limit=limit)
            print(f"\nMở tài khoản Tín dụng thành công!")

        else:
            try:
                rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
            except ValueError:
                print("Lãi suất không hợp lệ.")
                return None
            acc = HybridAccount(acc_number, owner, interest_rate=rate)
            print(f"\nMở tài khoản Đa năng (Hybrid) thành công!")

        print(f"Chủ tài khoản: {acc.owner_name}")
        accounts.append(acc)
        return acc

    except ValueError as e:
        print(f"Lỗi: {e}")
        return None