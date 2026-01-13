from django.urls import path
from Guest import views
app_name="Guest"

urlpatterns=[
    path("UserRegistration/",views.UserRegistration,name="UserRegistration"),
    path('Ajaxplace/',views.Ajaxplace,name="Ajaxplace"),
    path("Login/",views.login,name="login"),

]