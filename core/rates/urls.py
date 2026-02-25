from django.urls import path
from .views import rates_home_view, count_home_view, history_home_view, exchange, create_product
urlpatterns = [
    path('', view = rates_home_view, name = 'rates'),
    path('count/<slug:currency>/', view =count_home_view, name = 'count'),
    path('history/', view = history_home_view, name = 'history'),
    path('exchange/<slug:currency1>/<int:amount>/', view = exchange, name = 'exchange'),
    path('create_product/', view = create_product, name = 'create_product')
]