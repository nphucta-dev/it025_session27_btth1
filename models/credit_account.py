from .base_account import BaseAccount


class CreditAccount(BaseAccount):
    """Tài khoản tín dụng - cho phép số dư âm trong giới hạn credit_limit."""

    def __init__(self, account_number, owner_name, credit_limit=20_000_000, balance=0):
        super().__init__(account_number, owner_name, balance)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        """Nạp tiền / trả nợ - tăng số dư (giảm nợ)."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._set_balance(self.balance + amount)
        print(f"Nạp tiền / Trả nợ thành công!")
        print(f"Số dư hiện tại: {self.balance:,.0f} VND")

    def withdraw(self, amount):
        """Rút tiền - cho phép âm, nhưng không vượt quá credit_limit. Bẫy 2."""
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        new_balance = self.balance - amount
        if new_balance < -self.credit_limit:
            raise ValueError(
                f"Vượt quá hạn mức thấu chi cho phép. "
                f"Hạn mức: {self.credit_limit:,.0f} VND, "
                f"Số dư sau giao dịch sẽ là: {new_balance:,.0f} VND."
            )
        self._set_balance(new_balance)
        print(f"Rút tiền thành công! (Sử dụng hạn mức thấu chi)")
        print(f"Số tiền rút   : {amount:,.0f} VND")
        print(f"Số dư hiện tại: {self.balance:,.0f} VND")

    def __str__(self):
        return super().__str__() + f"\nHạn mức tín dụng: {self.credit_limit:,.0f} VND"