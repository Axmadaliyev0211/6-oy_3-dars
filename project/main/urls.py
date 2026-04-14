from django.urls import path

from .views import home,car_detail, car_we

urlpatterns = [
    path('', home, name='home'),
    path('cars/<int:car_id>/', car_detail, name='detail'),
    path('company/<int:car_id>/', car_we, name='about')
]