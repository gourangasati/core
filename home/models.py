from django.db import models
from django.contrib.auth.models import User # It represents users registered in your system (with username, password, email, etc.).

# this is a database model, create a table for it 
# Each **attribute** inside this class becomes a **column** in the table.
class Receipt(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True) # creates a many-to-one relationship with the User table.
    name = models.CharField(max_length=100, default='devil')
    price = models.IntegerField(default=0)
    quantity = models.IntegerField(default =0)
    total = models.IntegerField(default=0)