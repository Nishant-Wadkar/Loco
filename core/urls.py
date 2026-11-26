from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('societies/', views.societies_list, name='societies'),
    path('events/', views.events_list, name='events'),
    path('businesses/', views.businesses_list, name='businesses'),
    path('alerts/', views.alerts_list, name='alerts'),
    path('help/', views.help_list, name='help'),
    path('needs/', views.needs_list, name='needs'),
    path('chat/', views.chat_list, name='chat'),
]
