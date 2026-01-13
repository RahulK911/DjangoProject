from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *

def UserRegistration(request):
    district=tbl_district.objects.all()
    place=tbl_place.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txta_address")
        photo=request.FILES.get("file_photo")
        place=tbl_place.objects.get(id=request.POST.get("sel_place"))
        password=request.POST.get("password")
        tbl_user.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,user_photo=photo,user_place=place,user_password=password)
        return render(request,"Guest/UserRegistration.html")
    else:
        return render(request,"Guest/UserRegistration.html",{"district":district,"place":place})


def Ajaxplace(request):
    did = request.GET.get('did')
    place=tbl_place.objects.filter(district=did)
    return render(request,"Guest/Ajaxplace.html",{'place':place})

def login(request):
    if request.method == "POST":
        email=request.POST.get("txt_mail")
        password=request.POST.get("password")
        adminCount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        userCount=tbl_user.objects.filter(user_email=email,user_password=password).count()
        if adminCount>0:
             adminData=tbl_admin.objects.get(admin_email=email,admin_password=password)
             request.session['aid']=adminData.id
             return redirect('Admin:Homepage')
        elif userCount>0:
            userData=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userData.id
            return redirect('User:Homepage')
        
        else:
            return render(request,"Guest/Login.html")
    else:
        return render(request,"Guest/Login.html")
