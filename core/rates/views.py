from django.shortcuts import render
from django.http import HttpResponse
from .models import Rates
import datetime
import Product
# Create your views here.
def rates_home_view(request):
    exchange_rates = {
        "USD": 493, 
        "EUR": 540,
        "RUB": 6
    }
    return HttpResponse(f"""
    <a href="count/USD">USD</a><br>
    <a href="count/EUR">EUR</a><br>
    <a href="count/RUB">RUB</a><br>
                        """);

def count_home_view(request, currency):
    exchange_rates = {
        "USD": 493, 
        "EUR": 540,
        "RUB": 6
    }
    if currency in exchange_rates:
        return HttpResponse(f"1 {currency} is {exchange_rates[currency]} tenge")

today = datetime.date.today()
yesterday = today - datetime.timedelta(days=1)
def history_home_view(request):
    return HttpResponse(f'Вчера {yesterday} курс был 492 тенге, сегодня {today} курс 493 тенге')

def rates_home_view(request):
    rates_from_db = Rates.objects.all()
    for rate in rates_from_db:
        print(rate.currency)
        print(rate.rate)
        print('-----------------------')

    return HttpResponse(f"""
    <a href='http://127.0.0.1:8000/USD/'>go to FAQ</a>
    """
    )

def exchange(request, currency1, amount):
    currency_rate =  Rates.objects.get(currency=currency1)
    result = amount * currency_rate.rate
    return HttpResponse(f"{result}")

def create_product(request):
    new_product = Product(name="HP Probook 450 G8", price=5400000, stock=35, is_available=True)
    new_product.save()
    

    new_product1 = Product(name="HP Probook 450 G8", price=5400000, stock=35, is_available=True)
    new_product1.save()

    new_product1 = Product(name="HP Probook 450 G8", price=5400000, stock=35, is_available=True)
    new_product1.save()

    new_product1 = Product(name="HP Probook 450 G8", price=5400000, stock=35, is_available=True)
    new_product1.save()
    return HttpResponse(f"Продукт {new_product1.name} успешно создан")