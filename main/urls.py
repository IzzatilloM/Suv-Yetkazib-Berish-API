from django.urls import path
from main.views import *

urlpatterns = [
    path('waters/', WaterListAPIView.as_view()),
    path('waters/post', WaterPostAPIView.as_view()),
    path('water/', WaterRetrieveUpdateDestroyAPIView.as_view()),
    path('clients/', ClientListAPIView.as_view()),
    path('clients/post', ClientPostSerializer.as_view()),
    path('client/', ClientRetrieveUpdateDeleteAPIView.as_view()),
    path('orders/', OrderListCreateView.as_view()),
    path('drivers/', DriverListAPIView.as_view()),
    path('driver/', DriverRetrieveAPIView.as_view()),

]