from django.db import models


# Create your models here.
class Expense(models.Model):
    description = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(choices=[
        ('food', 'Food'),
        ('transport', 'Transport'),
        ('shopping', 'Shopping'),
        ('entertainment', 'Entertainment'),
        ('bills', 'Bills'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=[
        ('yangi', 'Yangi'),
        ('eski', 'Eski'),
    ], default='yangi')

    def __str__(self):
        return f"{self.description} - {self.amount} on {self.created_at.strftime('%Y-%m-%d')}"