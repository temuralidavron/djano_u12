from django.urls import path
from .views import get_new,create_new

urlpatterns=[
    path('',get_new,name='new-list'),
    path('create/',create_new,name='new-create'),
]