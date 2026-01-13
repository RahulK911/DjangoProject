from django.urls import path
from Admin import views
app_name="Admin"

urlpatterns=[
    path('District/',views.district,name="district"),
    path('deletedistrict/<int:did>',views.deletedistrict,name="deletedistrict"),
    path('editdistrict/<int:id>',views.editdistrict,name="editdistrict"),


    path('Category/',views.category,name="category"),
    path('deletecategory/<int:did>',views.deletecategory,name="deletecategory"),
    path('editcategory/<int:id>',views.editcategory,name="editcategory"),

    path('Brand/',views.brand,name="brand"),
    path('deletebrand/<int:id>',views.deletebrand,name="deletebrand"),
    path('editbrand/<int:id>',views.editbrand,name="editbrand"),

    path('Place/',views.place,name="Place"),
    path('deleteplace/<int:id>',views.deleteplace,name="deleteplace"),
    path('editplace/<int:id>',views.editplace,name="editplace"),

    path('SubCategory/',views.SubCategory,name="SubCategory"),
    path('deletesubcat/<int:id>',views.deletesubcat,name="deletesubcat"),
    path('editsubcat/<int:id>',views.editsubcat,name='editsubcat'),

    path('AdminRegistration/',views.Registration,name="Admin"),
    path('Product/',views.product,name="product"),
    path('AjaxSubcategory/',views.AjaxSubcategory,name="AjaxSubcategory"),
    path('HomePage/',views.homepage,name="Homepage"),

    path("UserList/",views.userlist,name="userlist"),

    path('viewcomplaint/',views.ViewComplaint,name="ViewComplaint"),
    path('Reply/<int:id>',views.reply,name="reply"),
    path('Block/<int:bid>',views.Block,name="Block"),
    path('Unblock/<int:uid>',views.Unblock,name="Unblock")


]