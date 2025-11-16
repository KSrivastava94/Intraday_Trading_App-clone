from django.db import models

class StockData(models.Model):
    symbol = models.CharField(max_length=10)
    timestamp = models.DateTimeField()
    open_price = models.FloatField()
    close_price = models.FloatField()
    high_price = models.FloatField()
    low_price = models.FloatField()
    volume = models.BigIntegerField()

class TradeSignal(models.Model):
    symbol = models.CharField(max_length=10)
    signal = models.CharField(max_length=10)  # BUY, SELL, HOLD
    timestamp = models.DateTimeField(auto_now_add=True)
    price = models.FloatField()

