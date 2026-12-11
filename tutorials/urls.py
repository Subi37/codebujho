from django.urls import path
from . import views

app_name = 'tutorials'

urlpatterns = [
    path('', views.home, name='home'),
    path('placement-sheet/', views.placement_sheet, name='placement_sheet'),
    path('search/', views.search_topics, name='search'),
    path('api/search/', views.search_api, name='search_api'),
    path('request-topic/', views.request_topic, name='request_topic'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
    path('privacy-policy/', views.privacy_policy_page, name='privacy_policy'),
    path('disclaimer/', views.disclaimer_page, name='disclaimer'),
    path('terms/', views.terms_page, name='terms'),
    path('topic/<slug:slug>/', views.topic_detail, name='topic_detail'),
]
