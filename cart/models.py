from django.db import models
from django.utils.translation import gettext_lazy as _
from accounts.models import User   
from store.models import Product, Order

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='users_name')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='products_name')
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _("Корзина")
        verbose_name_plural = _("Корзины")