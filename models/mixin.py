class DigitalPremiumMixin:
    """
    Mixin cung cấp tính năng hoàn tiền cao cấp.
    Không kế thừa BaseAccount - đây là lớp bổ trợ độc lập.
    """

    def cashback_reward(self, amount):
        """
        Hoàn tiền 1% nếu giao dịch > 5,000,000 VND.
        self._set_balance và self.balance được inject khi kết hợp qua đa kế thừa.
        """
        if amount > 5_000_000:
            reward = amount * 0.01
            self._set_balance(self.balance + reward)
            print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({reward:,.0f} VND) vào tài khoản!")
            return reward
        return 0