from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('products/', views.products, name="products"),
    path('cart/', views.cart, name="cart"),
    path('favourites/', views.favourites, name="favourites"),
    path('orders/',views.orders,name="orders"),
    path('payment/',views.payment,name="payment"),

    path('add-to-cart/<int:id>/', views.add_to_cart, name="add_to_cart"),
    path('add-to-favourites/<int:id>/', views.add_to_favourites, name="add_to_favourites"),
    path('remove-from-cart/<int:id>/', views.remove_from_cart, name="remove_from_cart"),
    path('remove-from-favourites/<int:id>/', views.remove_from_favourites, name="remove_from_favourites"),
    path('add_to_orders/', views.add_to_orders, name='add_to_orders'),
 


     path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    path('payment_form',views.payment_form,name="payment_form"),


    path('success',views.success,name="success"),
    path('invoice/<int:id>/',views.invoice,name="invoice"),
    path('status/<int:id>',views.status,name="status"),



    #admin

    path('admin_dashboard',views.admin_dashboard,name="admin_dashboard"),
    path('admin_orders',views.admin_orders,name="admin_orders"),
    path('update_form/<int:id>/',views.update_form,name="update_form"),
    path('update_order/<int:id>/',views.update_order,name="update_order"),

    #add_product

    path('add_product',views.add_product,name="add_product"),
    path('admin_products',views.admin_products,name="admin_products"),


    #delete_product
    path('delete_product/<int:id>/',views.delete_product,name="delete_product"),

    path('delete_order/<int:id>/',views.delete_order,name="delete_order"),

    path('overview',views.overview,name="overview"),
    

    #user
    path('user_details',views.user_details,name="user_details"),
    path('delete_user/<int:id>/',views.delete_user,name="delete_user"),


    path('view_user_order/<int:id>/',views.view_user_order,name="view_user_order"),

    path('add_user',views.add_user,name="add_user"),

    path('cancel_order/<int:id>/',views.cancel_order,name="cancel_order"),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
