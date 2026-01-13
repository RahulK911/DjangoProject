from django.urls import path
from User import views
app_name="User"

urlpatterns=[path('Homepage/',views.homepage,name="Homepage"),
             path("MyProfile/",views.myprofile,name="myprofile"),
             path("EditProfile",views.editprofile,name="editprofile"),
             path("ChangPassword",views.changepassword,name="changepassword"),
             path("Complaint/",views.complaint,name="complaint"),
             path('ViewComplaint/',views.viewcomplaint,name="viewcomplaint"),
             path('CheckPneumonia/',views.CheckPneumonia,name="CheckPneumonia"),

]