from models import SavingsAccount


def menu_interest(current_account):
    """Chức năng 4: Áp dụng lãi suất định kỳ."""
    if current_account is None:
        print("Chưa có tài khoản.")
        return

    # isinstance kiểm tra cả SavingsAccount lẫn HybridAccount (vì Hybrid kế thừa Savings)
    if not isinstance(current_account, SavingsAccount):
        print("Tính năng này không hỗ trợ cho tài khoản Tín dụng.")
        return

    print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
    before = current_account.balance
    interest = current_account.apply_interest()
    print(f"Số dư trước tính lãi      : {before:,.0f} VND")
    print(f"Lãi suất năm              : {current_account.interest_rate * 100:.1f}%")
    print(f"Tiền lãi nhận được        : +{interest:,.0f} VND")
    print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,.0f} VND")