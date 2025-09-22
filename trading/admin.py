from django.contrib import admin
from . import models
# Register your models here.


@admin.register(models.Instrument)
class InstrumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'symbol', 'created_at', 'updated_at')


@admin.register(models.Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('user', 'label', 'total_value', 'created_at', 'updated_at')
    list_filter = ('user',)
    search_fields = ('user',)
    ordering = ('-created_at',)


@admin.register(models.PortfolioInstrument)
class PortfolioInstrumentAdmin(admin.ModelAdmin):
    list_display = ('portfolio', 'instrument', 'quantity', 'average_price', 'current_value', 'created_at', 'updated_at')
    list_filter = ('portfolio', 'instrument')
    search_fields = ('portfolio', 'instrument')
    ordering = ('-created_at',)


@admin.register(models.Trade)
class TradeAdmin(admin.ModelAdmin):
    list_display = ('user', 'instrument', 'trade_type', 'quantity', 'price', 'status', 'executed_at', 'created_at', 'updated_at')
    list_filter = ('trade_type', 'created_at')
    search_fields = ('portfolio__label', 'instrument__symbol')
    ordering = ('-created_at',)