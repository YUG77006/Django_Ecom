from django.urls import path
from electronics import views

urlpatterns = [
    path('', views.home, name='home'),
    path('mobiles/', views.mobiles, name='mobiles'),
    path('laptops/', views.laptops, name='laptops'),
    path('update/<int:id>/', views.update_data, name='update_data'),
    path('delete/<int:id>/', views.delete_data, name='deletedata'),
]