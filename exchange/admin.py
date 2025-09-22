from django.contrib import admin

# Register your models here.
from . import models

@admin.register(models.Exchange)
class ExchangeAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'api_endpoint', 'created_at', 'updated_at')
    list_filter = ('name', 'created_at')
    search_fields = ('name', 'created_at')
    ordering = ('-created_at',)


@admin.register(models.MarketPriceHistory)
class MarketPriceHistoryAdmin(admin.ModelAdmin):
    list_display = ('instrument', 'price', 'created_at')
    list_filter = ('instrument', 'price')
    search_fields = ('instrument', 'price', 'created_at')
    ordering = ('-created_at',)


@admin.register(models.ExchangeInstrument)
class ExchangeInstrumentAdmin(admin.ModelAdmin):
    list_display = ('exchange', 'instrument', 'created_at', 'updated_at')
    list_filter = ('exchange', 'instrument')
    search_fields = ('exchange', 'instrument', 'created_at')
    ordering = ('-created_at',)
