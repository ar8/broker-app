from django.db import models
from django.conf import settings


# -----------------------------
# Instrument
# Description: my company catalog of financial instrument(asset) used for trading e.g Crypto, Stocks
# -----------------------------
class Instrument(models.Model):
    id = models.BigAutoField(primary_key=True)
    INSTRUMENT_TYPE_CHOICES = [
        ('stock', 'Stock'),
        ('crypto', 'Crypto'),
        ('bonds', 'Bonds'),
    ]

    symbol = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    instrument_type = models.CharField(
        max_length=10,
        choices=INSTRUMENT_TYPE_CHOICES
    )
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.symbol})"

    class Meta:
        db_table = 'instrument'
        verbose_name = 'Instrument'
        verbose_name_plural = 'Instruments'


# -----------------------------
# Portfolio
# description: collection of financial assets that a user owns
# -----------------------------
class Portfolio(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_profile = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='portfolios')
    label = models.CharField(max_length=100)
    total_value = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'portfolio'
        verbose_name = 'Portfolio'
        verbose_name_plural = 'Portfolios'

    def __str__(self):
        return f"{self.label}"


# -----------------------------
# PortfolioInstrument
# Description: represent a single asset inside the portfolio, is the mapping of user portfolio to for a single instrument  by exchange
# -----------------------------
class PortfolioInstrument(models.Model):
    id = models.BigAutoField(primary_key=True)
    portfolio = models.ForeignKey('Portfolio', on_delete=models.CASCADE, related_name='portfolio_instruments')
    instrument = models.ForeignKey(
        'Instrument',
        on_delete=models.CASCADE,
        related_name='portfolio_instruments'
    )
    exchange = models.ForeignKey(
        'Exchange',
        on_delete=models.CASCADE,
        related_name='portfolio_instruments'
    )
    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    # current_value =  MarketPriceHistory.price where PortfolioInstrument.instrument=MarketPriceHistory.instrument && PortfolioInstrument.exchange=MarketPriceHistory.exchange order by created_at.ASC
    current_value = models.DecimalField(max_digits=20, decimal_places=2)
    # average_price = SUM(MarketPriceHistory.price)/COUNT(MarketPriceHistory.price) where PortfolioInstrument.instrument=MarketPriceHistory.instrument && PortfolioInstrument.exchange=MarketPriceHistory.exchange
    average_price = models.DecimalField(max_digits=20, decimal_places=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'portfolio_instrument'
        verbose_name = 'Portfolio Instrument'
        verbose_name_plural = 'Portfolio Instruments'

    def __str__(self):
        return f"{self.instrument.symbol} in {self.portfolio.label}"


# -----------------------------
# Trade
# Description: action of buy/sell orders instruments/asset
# -----------------------------
class Trade(models.Model):
    TRADE_TYPE_CHOICES = [
        ('buy', 'Buy'),
        ('sell', 'Sell'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('executed', 'Executed'),
        ('cancelled', 'Cancelled'),
    ]

    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='trades')
    # for reporting porpuse  is better to keep  user(fk), exchange(fk), instrument(fk) in order to have a better/quick access to data
    instrument = models.ForeignKey('Instrument', on_delete=models.CASCADE, related_name='trades')
    # returns all Trade objects linked to this Exchange use exchange.trades.all()
    exchange = models.ForeignKey('Exchange', on_delete=models.CASCADE, related_name='trades')
    trade_type = models.CharField(max_length=4, choices=TRADE_TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    # price is get from `MarketPriceHistory`  using instrument(fk), exchange(fk)
    price = models.DecimalField(max_digits=20, decimal_places=8)
    total_amount = models.DecimalField(max_digits=20, decimal_places=8)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    executed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'trade'
        verbose_name = 'Trade'
        verbose_name_plural = 'Trades'

    def __str__(self):
        return f"{self.trade_type.capitalize()} {self.quantity} {self.instrument.symbol} by {self.user}"
