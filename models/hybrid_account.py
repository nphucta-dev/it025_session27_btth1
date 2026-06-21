from .savings_account import SavingsAccount
from .mixin import DigitalPremiumMixin


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    """
    Tài khoản đa năng thế hệ mới - đa kế thừa.

    MRO: HybridAccount → SavingsAccount → BaseAccount → ABC → DigitalPremiumMixin → object
    Python tìm phương thức theo thứ tự này (thuật toán C3 Linearization).
    """

    def __init__(self, account_number, owner_name, interest_rate=0.05, balance=0):
        # super() theo MRO sẽ gọi SavingsAccount.__init__
        super().__init__(account_number, owner_name, interest_rate, balance)

    def deposit(self, amount):
        """Nạp tiền + tự động kích hoạt cashback nếu đủ điều kiện."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._set_balance(self.balance + amount)
        print(f"Nạp tiền thành công!")
        self.cashback_reward(amount)
        print(f"Số dư mới: {self.balance:,.0f} VND")