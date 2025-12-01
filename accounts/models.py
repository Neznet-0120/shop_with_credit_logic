from django.db import models


class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    photo = models.ImageField(upload_to='user_photos/', blank=True, null=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
    
    
class SellerReuqest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='seller_requests')
    passport_id = models.ImageField(upload_to='seller_requests/passport_ids/')
    request_date = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=False)
    bio = models.TextField(blank=True, related_name='Расскажите_о_себе')

    def __str__(self):
        return f"Seller Request by {self.user.username} - {'Approved' if self.approved else 'Pending'}"
    