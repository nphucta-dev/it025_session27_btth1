class VNPayGateway:
    """Cổng thanh toán VNPay."""

    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")


class ViettelMoneyGateway:
    """Cổng thanh toán Viettel Money."""

    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang xử lý thanh toán cho {account.owner_name}...")
        account.withdraw(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")


def process_payment(payment_gateway, account, amount):
    """
    Duck Typing: không quan tâm gateway thuộc class nào,
    chỉ cần có phương thức execute_pay(). Bẫy 4.
    """
    try:
        payment_gateway.execute_pay(account, amount)
    except AttributeError:
        print("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp.")


def menu_payment(current_account):
    """Chức năng 6: Thanh toán hóa đơn qua cổng trung gian (Duck Typing)."""
    if current_account is None:
        print("Chưa có tài khoản.")
        return

    print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
    print("1. Thanh toán qua VNPay")
    print("2. Thanh toán qua Viettel Money")
    choice = input("Chọn cổng thanh toán (1-2): ").strip()

    gateways = {"1": VNPayGateway(), "2": ViettelMoneyGateway()}
    if choice not in gateways:
        print("Lựa chọn không hợp lệ.")
        return

    try:
        raw = input("Nhập số tiền hóa đơn: ").replace(",", "")
        amount = float(raw)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Số tiền không hợp lệ.")
        return

    process_payment(gateways[choice], current_account, amount)