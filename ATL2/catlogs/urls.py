from django.urls import path
from ...t.ATL3.catlogs import views
urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.books),
    path('authors/', views.authors),
    path('borrowed/', views.borrowed),
]