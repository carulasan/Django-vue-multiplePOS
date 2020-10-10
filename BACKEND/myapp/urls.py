from django.urls import path
from myapp import views


urlpatterns = [
    path('', views.index, name='index'),
    path('transaction/', views.index, name='index'),    
    path('products/', views.index, name='index'), 
    path('supplies/', views.index, name='index'),    
    path('expenses/', views.index, name='index'),   
    path('dashboard/', views.index, name='index'),
    path('export/', views.index, name='index'),
    path('pending/', views.index, name='index'),
    path('reports/', views.index, name='index'),    
    path('accounts/', views.index, name='index'),  
    path('create_user_employee/', views.create_user_employee, name='create_user_employee_information'),  
    path('update_user_employee/', views.update_employee_information, name='update_user_employee_information'), 
    path('change_password/', views.change_password, name='change_password'), 
    path('user_login/',views.user_login,name='user_login'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('export_to_xls/<int:date_start_year>/<int:date_start_month>/<int:date_start_day>/<int:date_end_year>/<int:date_end_month>/<int:date_end_day>/',views.export_to_xls,name='export_xls'),
    path('export_to_excell_all_orders/',views.exportAllOrders,name='export_to_excell_all_orders'),


    path('OrderBetweenTwoDate/',views.OrderBetweenTwoDate,name='OrderBetweenTwoDate'),
 
    path('usersLength/',views.getUserExist,name='getUserExist'),

    path('mail/',views.send_email,name='send_email'),
    path('hello/',views.hello_world,name='hello_world'),


]



