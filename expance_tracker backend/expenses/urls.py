from django.urls import path
from expenses import views

urlpatterns = [
    path('expenses/', views.get_expenses, name='get_expenses'),
    path('expenses/create/', views.create_expense, name='create_expense'),
    path('expenses/update/<int:pk>/', views.update_expense, name='update_expense'),
    path('expenses/delete/<int:pk>/', views.delete_expense, name='delete_expense'),
]
