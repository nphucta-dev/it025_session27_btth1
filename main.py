from models import BaseAccount
from features import (
    menu_open_account,
    menu_account_info,
    menu_transaction,
    menu_interest,
    menu_overloading,
    menu_payment,
)


def select_current_account(accounts):
    """Đổi tài khoản đang hoạt động."""
    if not accounts:
        print("Chưa có tài khoản nào. Hãy tạo ở Chức năng 1.")
        return None
    print("\nChọn tài khoản hiện tại:")
    for i, acc in enumerate(accounts, 1):
        print(f"  {i}. {acc.account_number} - {acc.owner_name} ({type(acc).__name__})")
    try:
        idx = int(input("Số thứ tự: ")) - 1
        if 0 <= idx < len(accounts):
            return accounts[idx]
    except ValueError:
        pass
    print("Lựa chọn không hợp lệ.")
    return None


def main():
    accounts = []           # Danh sách tất cả tài khoản trong hệ thống
    current_account = None  # Tài khoản đang thao tác

    while True:
        print("\n" + "=" * 46)
        print("   VIETCOMBANK DIGIBANK PRO SIMULATOR")
        print("=" * 46)
        if current_account:
            print(f"  Tài khoản: {current_account.owner_name} ({type(current_account).__name__})")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin & Kiểm tra MRO")
        print("3. Giao dịch Nạp / Rút tiền (Đa hình)")
        print("4. Tích lũy / Áp dụng lãi suất định kỳ")
        print("5. Gộp tài khoản & So sánh (Overloading)")
        print("6. Thanh toán hóa đơn (Duck Typing)")
        print("7. Đổi tài khoản hiện tại")
        print("8. Thoát chương trình")
        print("=" * 46)

        choice = input("Chọn chức năng (1-8): ").strip()

        match choice:
            case "1":
                new_acc = menu_open_account(accounts)
                if new_acc:
                    current_account = new_acc
            case "2":
                menu_account_info(current_account)
            case "3":
                menu_transaction(current_account)
            case "4":
                menu_interest(current_account)
            case "5":
                menu_overloading(accounts, current_account)
            case "6":
                menu_payment(current_account)
            case "7":
                current_account = select_current_account(accounts)
            case "8":
                print("Cảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 8.")


if __name__ == "__main__":
    main()