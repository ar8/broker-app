from django.contrib import admin
from . import models


@admin.register(models.BankAccount)
class BankAccountAdmin(admin.ModelAdmin):
    list_display = ('account_number', 'user', 'balance', 'created_at', 'updated_at')
@admin.register(models.Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('id', 'bank_account', 'amount', 'transaction_type', 'created_at', 'updated_at')
