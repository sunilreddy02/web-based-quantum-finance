from django.db import models

class PortfolioRun(models.Model):
    index_name = models.CharField(max_length=50)
    stocks = models.TextField()
    investment = models.FloatField()
    lambda_risk = models.FloatField()
    budget_k = models.IntegerField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.index_name} - ₹{self.investment}"

