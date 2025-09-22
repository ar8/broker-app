from django.db import models
import requests
from django.core.exceptions import ValidationError


# -----------------------------
# Exchange
# Description: places or institutions that can give me information of instruments
# -----------------------------
class Exchange(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    api_endpoint = models.URLField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'exchange'
        verbose_name = 'Exchange'
        verbose_name_plural = 'Exchanges'

    def __str__(self) -> str:
        return self.name

    # 1. Load available instruments
    @classmethod
    def fetch_available_instruments(cls):
        """
        Skeleton to connects to a third-party API to retrieve available instruments and their prices.
        Returns a list of dictionaries with symbol, name, type, and price.
        """
        # TODO: replace with actual API URL
        api_url = "https://api.example.com/instruments"

        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            instruments = response.json()  # expects JSON list of instruments
        except requests.RequestException as e:
            raise ValidationError(f"Failed to fetch instruments: {str(e)}")

        # TODO: update local DB : Instrument
        return instruments

    @classmethod
    def execute_trade(self, trade_type: str, quantity: float):
        """
        Skeleton to executes a trade (buy or sell) for this instrument via a third-party API.
        :param trade_type: 'buy' or 'sell'
        :param quantity: number of units to trade
        :return: dict containing trade result
        """
        if trade_type not in ("buy", "sell"):
            raise ValidationError("trade_type must be 'buy' or 'sell'")

        # TODO:  replace with actual API URL
        api_url = "https://api.example.com/trade"
        payload = {
            "symbol": self.symbol,
            "trade_type": trade_type,
            "quantity": quantity
        }

        try:
            response = requests.post(api_url, json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()
        except requests.RequestException as e:
            raise ValidationError(f"Trade execution failed: {str(e)}")

        if not result.get("success", False):
            raise ValidationError(f"Trade failed: {result.get('message', 'Unknown error')}")

        # TODO: update local DB:  Trade
        return result


# -----------------------------
# ExchangeInstrument
# Description: which are the available instruments we manage per institution
# -----------------------------
class ExchangeInstrument(models.Model):
    id = models.BigAutoField(primary_key=True)
    exchange = models.ForeignKey(Exchange, on_delete=models.CASCADE, related_name='instruments')
    instrument = models.ForeignKey('trading.Instrument', on_delete=models.CASCADE, related_name='exchanges')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'exchange_instrument'
        verbose_name = 'Exchange Instrument'
        verbose_name_plural = 'Exchange Instruments'

    def __str__(self):
        return f"{self.exchange.name} - {self.instrument.symbol}"


# -----------------------------
# MarketPriceHistory
#  Description: how the price of instruments per institution change over time (to get the price we get latest value by created_at)
# -----------------------------
class MarketPriceHistory(models.Model):
    id = models.BigAutoField(primary_key=True)
    instrument = models.ForeignKey('trading.Instrument', on_delete=models.CASCADE, related_name='price_history')
    exchange = models.ForeignKey('Exchange', on_delete=models.CASCADE, related_name='price_history')
    price = models.DecimalField(max_digits=20, decimal_places=8)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'market_price_history'
        verbose_name = 'Market Price History'
        verbose_name_plural = 'Market Price Histories'

    def __str__(self):
        return f"{self.instrument.symbol} - {self.price} @ {self.created_at}"


