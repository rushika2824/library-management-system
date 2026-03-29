from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('add/', views.add_book),
    path('issue/', views.issue_book),
    path('return/<int:id>/', views.return_book),
    path('mybooks/', views.my_books),
    path('dashboard/', views.dashboard),
    path('signup/', views.signup),
]