from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    
    path('',views.home,name='home'),
     path('success/', views.success, name='success'), 
      path('about/', views.adout, name='about'),
    # path('contact/', views.contact, name='contact'),
    path("a/", views.a_page, name="a"),
     path("submit/", views.submit_form_view, name="submit_form"),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
      path("register/", views.register_view, name="register"),
      path('dashbord/',views.user_investments_view,name='dashbord'),
path('logout/', views.logout_view, name='logout'), 
path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
 path('admin-dashboard/<str:filter>/', views.admin_dashboard, name='admin_dashboard_filtered'),
  path("forgot-password/", views.forgot_password_view, name="forgot_password"),
    path("reset-password/<str:username>/", views.reset_password_view, name="reset_password"),

path("aboutt_page",views.adout_page,name="aboutt_page"),
path("contact_page",views.contact_page,name="contact_page"),
      
     
]
 

