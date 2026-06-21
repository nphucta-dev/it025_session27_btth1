from .base_account import BaseAccount


class SavingsAccount(BaseAccount):
    """Tài khoản tiết kiệm - rút tiền bị phạt 2% phí trước hạn."""

    def __init__(self, account_number, owner_name, interest_rate=0.05, balance=0):
        # super() gọi __init__ của BaseAccount - kế thừa toàn bộ logic cha
        super().__init__(account_number, owner_name, balance)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        """Nạp tiền bình thường vào số dư."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._set_balance(self.balance + amount)
        print(f"Nạp tiền thành công!")
        print(f"Số dư mới: {self.balance:,.0f} VND")

    def withdraw(self, amount):
        """Rút tiền - tự động trừ thêm 2% phí phạt rút trước hạn."""
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        penalty = amount * 0.02
        total = amount + penalty
        if total > self.balance:
            raise ValueError(
                f"Số dư không đủ. Cần {total:,.0f} VND (gồm phí phạt {penalty:,.0f} VND), "
                f"hiện có {self.balance:,.0f} VND."
            )
        self._set_balance(self.balance - total)
        print(f"Rút tiền thành công!")
        print(f"Số tiền rút               : {amount:,.0f} VND")
        print(f"Phí phạt rút trước hạn (2%): {penalty:,.0f} VND")
        print(f"Số dư còn lại             : {self.balance:,.0f} VND")

    def apply_interest(self):
        """Tính lãi theo lãi suất năm và cộng vào số dư."""
        interest = self.balance * self.interest_rate
        self._set_balance(self.balance + interest)
        return interest

    def __str__(self):
        return super().__str__() + f"\nLãi suất       : {self.interest_rate * 100:.1f}% / năm"