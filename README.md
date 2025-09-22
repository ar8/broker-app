# Brokerage Programming Challenge
## Description
Project is based on a broker app to sell and buy  crypto, stocks

Requirements/Stories
* Users will need to sign up and create user accounts.
* Users need to be able to link their bank accounts in order to deposit and withdraw funds.
* Users need to be able to buy and sell instruments such as stocks, bonds,cryptocurrencies, etc..
* Users need to be able to see current and historical performance of their investment portfolio.
* Brokerage Application needs to integrate with exchanges in order to:
    * Load a list of available instruments and their prices.
    * Execute trades (buy/sell).

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Database/Modules/Models
### Management
* UserProfile: id(pk, identity), user(fk,pk), phone_number, address, profile_picture, created_at, updated_at
* Notification: id(pk, identity), recipient, sender, message, title
* auditLog (audit_logs):id(pk, identity),  user(fk), action, path, ip_number, created_at
### Banking
* BankAccount(bank_account):user(fk), account_number(pk), bank_name, account_type, balance, currency, created_at, updated_at
* Transaction: id(pk, identity), user(fk), bank_account(fk), amount, transaction_type, status, created_at, updated_at
### Trading
* Instrument: my company catalog of financial instrument(asset) used for trading e.g Crypto, Stocks
    * id(pk, identity), symbol, name, description, instrument_type (stock, crypto), created_at, updated_at
* Portfolio: collection of financial assets that a user owns
    * id(pk, identity), UserProfile(fk), label, total_value, created_at, updated_at
    * CALCULATE VALUE `total_value` = `SUM(PortfolioInstrument.quantity * MarketPriceHistory.price) where PortfolioInstrument.instrument=MarketPriceHistory.instrument && PortfolioInstrument.exchange=MarketPriceHistory.exchange`
* PortfolioInstrument(portfolio_instrument): represent a single asset inside the portfolio, is the mapping of user portfolio to for a single instrument  by exchange
    * id(pk, identity), portfolio(fk), instrument(fk), exchange(fk), quantity, average_price, current_value, created_at, updated_at
    * CALCULATE VALUE `average_price` = `SUM(MarketPriceHistory.price)/COUNT(MarketPriceHistory.price) where PortfolioInstrument.instrument=MarketPriceHistory.instrument && PortfolioInstrument.exchange=MarketPriceHistory.exchange`
    * GET `current_value` =  `MarketPriceHistory.price where PortfolioInstrument.instrument=MarketPriceHistory.instrument && PortfolioInstrument.exchange=MarketPriceHistory.exchange order by created_at.ASC`
* trade: action of buy/sell instrument
        * id(pk, identity), user(fk), exchange(fk), instrument(fk), trade_type(buy/sell), quantity, price, total_amount, status, executed_at, created_at, updated_at
        * price is get from `MarketPriceHistory`  using instrument(fk), exchange(fk)
        * for reporting porpuse  is better to keep  user(fk), exchange(fk), instrument(fk) in order to have a better/quick access to data
### Exchange
* Exchange: places or institutions that can give me information of instruments
    * id(pk, identity), name, location, api_endpoint, created_at, updated_at
* ExchangeInstrument(exchange_instrument): which are the available instruments we manage per institution
    * id(pk, identity), exchange(fk), instrument(fk), created_at, updated_at
* MarketPriceHistory(market_price_history): how the price of instruments per institution change over time (to get the price we get latest value by created_at)
        *  id(pk), instrument(fk), exchange(fk), price, created_at

# local setup
* create virtual venv: `virtualenv -p /usr/local/bin/python3.12 venv`
* activate: `source venv/bin/activate`
* install pip-tool: `pip install pip-tools`
* get dependencies: `pip freeze`
* install dependencies: `pip install -r requirements.frozen`
* run server: `python manage.py runserver`
    * http://127.0.0.1:8000/admin/ 
* run test
    * `./manage.py test`
* run init migration: `python manage.py migrate`
* create super user: `python manage.py createsuperuser`
    * admin:admin
* create migrations based on models
    * `python manage.py makemigrations`
    * run migrations: `python manage.py migrate`


## Django project structure
```
django_project_project/
│── django_test_project/
│   ├── __init__.py
│   ├── asgi.py                # ASGI config for the project
│   ├── setting.py             # Django settings for  the project
│   ├── urls.py                # Manage app routing for views and restapi
│   ├── wsgi.py                # WSGI config for project
│   ├── manage.py              # Django's command-line utility for administrative tasks.
│   ├── db.sqlite3             # database for local run
│   ├── REAMDE.MD              # README file
│   ├── setup.cfg            		# project config to manage thing like flake8
│   ├── requirements.frozen    # frozen dependencies
│── management/                # a module named `management`
│   ├── __init__.py
│   ├── migrations/            # folder where all migrations for the module are placed
│   ├── templates/             # folder where all html template are place has be: templates/<MODULE_NAME>/file.html
│   ├── admin.py               # code to include module models in the django admin module for database
│   ├── api_views.py           # like the controller for the rest api when you are using restframework
│   ├── app.py                 # model definition created by django when run the command to create the module
│   ├── models.py              # all modules models goes here, tables definitation in model map, migrations use models here
│   ├── tests.py               # to create test cases for unit testing
│   ├── url.py             	   # to manage module routing
│   ├── views.py               # definitions of views in class formats, must be a class per view template

```






