from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
import requests
from decimal import Decimal


# -----------------------------
# BankAccount
# -----------------------------
class BankAccount(models.Model):
    class AccountType(models.TextChoices):
        CHECKING = 'checking', 'Checking'
        SAVINGS = 'savings', 'Savings'
        CREDIT = 'credit', 'Credit'
        OTHER = 'other', 'Other'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bank_accounts',
    )
    account_number = models.CharField(
        max_length=34,  # IBAN can be up to 34 chars; adjust as needed
        primary_key=True,
    )
    bank_name = models.CharField(max_length=255)
    account_type = models.CharField(
        max_length=20,
        choices=AccountType.choices,
        default=AccountType.CHECKING,
    )
    balance = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
    )
    currency = models.CharField(max_length=3)  # ISO 4217 code, e.g: USD, EUR
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'bank_account'
        verbose_name = 'Bank Account'
        verbose_name_plural = 'Bank Accounts'
        ordering = ['-created_at']  # newest first
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['bank_name']),
            models.Index(fields=['currency']),
        ]

    def __str__(self) -> str:
        return f'{self.bank_name} {self.account_number}'

    # validate the bank account with a third-party service
    @classmethod
    def validate_with_third_party(self):
        # TODO
        """
        Skeleton to connects to a third-party service to validate if the bank account is legitimate.
        Raises ValidationError if invalid.
        """
        # TODO  here I need to add the link
        api_url = "https://api.example.com/validate_account"
        payload = {
            "account_number": self.account_number,
            "bank_name": self.bank_name,
            "currency": self.currency,
        }

        try:
            response = requests.post(api_url, json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()
        except requests.RequestException as e:
            raise ValidationError(f"Third-party validation failed: {str(e)}")

        if not result.get("valid", False):
            raise ValidationError(f"Bank account {self.account_number} is not valid.")

        return True

    # use a third-party service to deposit funds
    @classmethod
    def deposit(self, amount: Decimal):
        # TODO
        """
        Skeleton to connects to a third-party service to deposit funds into the bank account.
        """
        if amount <= 0:
            raise ValidationError("Deposit amount must be greater than zero.")

        # TODO:  replace with actual API URL
        api_url = "https://api.example.com/deposit"
        payload = {
            "account_number": self.account_number,
            "amount": str(amount),
            "currency": self.currency
        }

        try:
            response = requests.post(api_url, json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()
        except requests.RequestException as e:
            raise ValidationError(f"Deposit failed: {str(e)}")

        if not result.get("success", False):
            raise ValidationError(f"Deposit failed: {result.get('message', 'Unknown error')}")

        # Update balance in local db after success: Transaction
        self.balance += amount
        self.save(update_fields=["balance", "updated_at"])

        return result

    # use a third-party service to withdraw funds
    @classmethod
    def withdraw(self, amount: Decimal):
        # TODO
        """
        Skeleton to connects to a third-party service to withdraw funds from the bank account.
        """
        if amount <= 0:
            raise ValidationError("Withdrawal amount must be greater than zero.")
        if self.balance < amount:
            raise ValidationError("Insufficient funds.")

        # TODO:  replace with actual API URL
        api_url = "https://api.example.com/withdraw"
        payload = {
            "account_number": self.account_number,
            "amount": str(amount),
            "currency": self.currency
        }

        try:
            response = requests.post(api_url, json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()
        except requests.RequestException as e:
            raise ValidationError(f"Withdrawal failed: {str(e)}")

        if not result.get("success", False):
            raise ValidationError(f"Withdrawal failed: {result.get('message', 'Unknown error')}")

        # Update balance in local db after success: Transaction
        self.balance -= amount
        self.save(update_fields=["balance", "updated_at"])

        return result


# -----------------------------
# Transaction
# -----------------------------
class Transaction(models.Model):
    id = models.BigAutoField(primary_key=True)

    class TransactionType(models.TextChoices):
        DEPOSIT = 'deposit', 'Deposit'
        WITHDRAWAL = 'withdrawal', 'Withdrawal'
        TRANSFER = 'transfer', 'Transfer'

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        COMPLETED = 'completed', 'Completed'
        FAILED = 'failed', 'Failed'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='transactions',
    )
    bank_account = models.ForeignKey(
        'BankAccount',
        on_delete=models.CASCADE,
        related_name='transactions',
    )
    amount = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    transaction_type = models.CharField(
        max_length=20,
        choices=TransactionType.choices,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'transaction'
        verbose_name = 'Transaction'
        verbose_name_plural = 'Transactions'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['bank_account']),
            models.Index(fields=['transaction_type']),
            models.Index(fields=['status']),
        ]
        constraints = [
            models.CheckConstraint(
                check=models.Q(amount__gte=0),
                name='transaction_amount_non_negative',
            ),
        ]

    def __str__(self) -> str:
        return f'{self.transaction_type} {self.amount} {self.status}'
