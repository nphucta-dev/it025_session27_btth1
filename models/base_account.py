from abc import ABC, abstractmethod


class BaseAccount(ABC):
    """Lớp trừu tượng định nghĩa bộ khung chuẩn cho mọi loại tài khoản."""

    # Class attribute - dùng chung cho tất cả tài khoản
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name, balance=0):
        if not BaseAccount.validate_account_number(account_number):
            raise ValueError("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        self.account_number = account_number
        self.owner_name = owner_name  # gọi setter để chuẩn hóa
        self.__balance = balance

    # ---------- Property ----------

    @property
    def balance(self):
        """Đọc số dư - không có setter trực tiếp, chỉ thay đổi qua deposit/withdraw."""
        return self.__balance

    @property
    def owner_name(self):
        return self.__owner_name

    @owner_name.setter
    def owner_name(self, name):
        """Tự động chuẩn hóa tên: in hoa + xóa khoảng trắng thừa."""
        self.__owner_name = " ".join(name.strip().upper().split())

    # ---------- Protected method để subclass cập nhật số dư ----------

    def _set_balance(self, value):
        """Protected - cho phép subclass chỉnh số dư sau khi đã validate xong."""
        self.__balance = value

    # ---------- Abstract Methods ----------

    @abstractmethod
    def deposit(self, amount):
        """Nạp tiền - mỗi loại tài khoản xử lý khác nhau (đa hình)."""
        pass

    @abstractmethod
    def withdraw(self, amount):
        """Rút tiền - mỗi loại tài khoản có quy tắc riêng (đa hình)."""
        pass

    # ---------- Operator Overloading ----------

    def __add__(self, other):
        """Cộng số dư hai tài khoản. Bẫy 3: kiểm tra kiểu trước khi cộng."""
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    def __lt__(self, other):
        """So sánh số dư. Bẫy 3: kiểm tra kiểu trước khi so sánh."""
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance

    # ---------- Static & Class Method ----------

    @staticmethod
    def validate_account_number(account_number):
        """Kiểm tra đúng 10 chữ số. Static vì không cần truy cập instance hay class."""
        return isinstance(account_number, str) and account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        """Cập nhật tên ngân hàng trên TOÀN HỆ THỐNG - cls trỏ đến class, không phải instance."""
        cls.bank_name = new_name

    def __str__(self):
        return (
            f"Loại tài khoản : {type(self).__name__}\n"
            f"Ngân hàng      : {self.bank_name}\n"
            f"Số tài khoản   : {self.account_number}\n"
            f"Chủ tài khoản  : {self.owner_name}\n"
            f"Số dư          : {self.balance:,.0f} VND"
        )