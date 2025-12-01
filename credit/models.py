from django.db import models
from django.utils.translation import gettext_lazy as _
from accounts.models import User
from store.models import Product, Order


class CreditAccount(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='credit_account')
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Кредитный счет")
        verbose_name_plural = _("Кредитные счета")

    def __str__(self):
        return f"Credit Account of {self.user.username} - Balance: {self.balance}"