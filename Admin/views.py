from django.shortcuts import render
from Admin.models import *
from Guest.models import *
from User.models import *

def district(request):
    district = tbl_district.objects.all()
    if request.method == "POST":
        district = request.POST.get("district")
        tbl_district.objects.create(district_name=district)
        return render(request,'Admin/District.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Admin/District.html',{"district":district})
    
def deletedistrict(request,did):
    tbl_district.objects.get(id=did).delete()
    return render(request,"Admin/District.html",{'msg':"Data Deleted.."})


def editdistrict(request,id):
    editdata=tbl_district.objects.get(id=id)
    district = tbl_district.objects.all()
    if request.method == "POST":
        districtname = request.POST.get('district')
        editdata.district_name = districtname
        editdata.save()
        return render(request,"Admin/District.html",{'msg':"Data Updated.."})
    else:
        return render(request,"Admin/District.html",{'editdata':editdata,'district':district})

def category(request):
    category = tbl_category.objects.all()
    if request.method == "POST":
        category = request.POST.get('txt_ctgry')
        tbl_category.objects.create(category_name=category)
        return render(request,'Admin/Category.html',{"msg":"Data inserted.."})
    else:
        return render(request,'Admin/Category.html',{"category":category})

def deletecategory(request,did):
    tbl_category.objects.get(id=did).delete()
    return render(request,"Admin/category.html",{'msg':"Data Deleted"})

def editcategory(request,id):
    editdata=tbl_category.objects.get(id=id)
    category=tbl_category.objects.all()
    if request.method == "POST":
        categoryname = request.POST.get('txt_ctgry')
        editdata.category_name = categoryname
        editdata.save()
        return render(request,"Admin/category.html",{'msg':'Data Updated'})
    else:
        return render(request,'Admin/category.html',{"editdata":editdata,"category":category})
    

def brand(request):
    brand = tbl_brand.objects.all()
    if request.method == "POST":
        brand = request.POST.get('txt_brand')
        tbl_brand.objects.create(brand_name=brand)
        return render(request,'Admin/Brand.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Admin/Brand.html',{"brand":brand})
    
def deletebrand(request,id):
    tbl_brand.objects.get(id=id).delete()
    return render(request,'Admin/Brand.html',{'msg':"Brand Deleted"})

def editbrand(request,id):
    editdata=tbl_brand.objects.get(id=id)
    brand=tbl_brand.objects.all()
    if request.method == "POST":
        brandname= request.POST.get("txt_brand")
        editdata.brand_name=brandname
        editdata.save()
        return render(request,"Admin/brand.html",{"msg":"BrandName Edited"})
    else:
        return render(request,"Admin/brand.html",{'editdata':editdata,"brand":brand})
        

def place(request):
    district = tbl_district.objects.all()
    places=tbl_place.objects.all()
    if request.method == "POST":    
        district_id= tbl_district.objects.get(id=request.POST.get("sel_district"))
        place = request.POST.get("txt_place")
        tbl_place.objects.create(place_name=place,district=district_id)
        return render(request,"Admin/Place.html",{"msg":"Data Inserted.."})
    else:
        return render(request,"Admin/Place.html",{'district':district,"places":places})

def SubCategory(request):
    subcategory=tbl_subcategory.objects.all()
    category = tbl_category.objects.all()
    if request.method == "POST":
        category_id=tbl_category.objects.get(id=request.POST.get("sel_Category"))
        subcategory= request.POST.get("txt_sub")
        tbl_subcategory.objects.create(subcategory_name=subcategory,category=category_id)
        return render(request,"Admin/SubCategory.html",{"msg":"Data Inserted"})
    else:
        return render(request,"Admin/SubCategory.html",{'category':category,'subcategory':subcategory})
    
def deleteplace(request,id):
    tbl_place.objects.get(id=id).delete()
    return render(request,'Admin/place.html',{"msg":"Place Deleted"})

def deletesubcat(request,id):
    tbl_subcategory.objects.get(id=id).delete()
    return render(request,"Admin/SubCategory.html",{"msg":"SubCategory Deleted"})

def editplace(request,id):
    editdata=tbl_place.objects.get(id=id)
    place=tbl_place.objects.all()
    district=tbl_district.objects.all()
    if request.method == "POST":
        place = request.POST.get("txt_place")
        district=tbl_district.objects.get(id=request.POST.get("sel_district"))
        editdata.place_name=place
        editdata.district=district
        editdata.save()
        return render(request,"Admin/Place.html",{"msg":"Data Updated"})
    else:
        return render(request,"Admin/Place.html",{"editdata":editdata,"places":place,"district":district})
    
def editsubcat(request,id):
    editsubcat=tbl_subcategory.objects.get(id=id)
    subcategory=tbl_subcategory.objects.all()
    category=tbl_category.objects.all()
    if request.method == "POST":
        subcategory=request.POST.get("txt_sub")
        editsubcat.subcategory_name=subcategory
        category=tbl_category.objects.get(id=request.POST.get("sel_Category"))
        editsubcat.category=category
        editsubcat.save()
        return render(request,'Admin/SubCategory.html',{"msg":"SubCategory Updated"})
    else:
        return render(request,"Admin/SubCategory.html",{"editdata":editsubcat,"subcategory":subcategory,"category":category})
    



def Registration(request):
    admin=tbl_admin.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        password=request.POST.get("password")
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return render(request,'Admin/AdminRegistration.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Admin/AdminRegistration.html',{"admin":admin})
        
def product(request):
    product=tbl_product.objects.all()
    category=tbl_category.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_name")
        subcategory=tbl_subcategory.objects.get(id=request.POST.get("sel_subcat"))
        photo=request.FILES.get("file_photo")
        price=request.POST.get("txt_price")
        description=request.POST.get("txta_description")
        tbl_product.objects.create(product_name=name,subcategory=subcategory,product_photo=photo,product_price=price,product_description=description)
        return render(request,"Admin/Product.html",{"msg":"data inserted"})
    else:
        return render(request,"Admin/Product.html",{"Category":category,"product":product})

def AjaxSubcategory(request):
    did = request.GET.get('did')
    subcategory=tbl_subcategory.objects.filter(category=did)
    return render(request,"Admin/Ajaxsubcategory.html",{'subcategory':subcategory})   

def homepage(request):
    return render(request,"Admin/Homepage.html") 

def userlist(request):
    userlist=tbl_user.objects.all()
    return render(request,"Admin/UserList.html",{"userlist":userlist})

def ViewComplaint(request):
    ViewComplaint=tbl_complaint.objects.all()
    return render(request,"Admin/viewcomplaint.html",{'complaint':ViewComplaint})

def reply(request,id):
    complaintdata=tbl_complaint.objects.get(id=id)
    if request.method=="POST":
        reply=request.POST.get("reply_txt")
        complaintdata.complaint_reply=reply
        complaintdata.complaint_status=1
        complaintdata.save()
        return render(request,"Admin/viewcomplaint.html",{"msg":"Replied"})
    else:
        return render(request,"Admin/Reply.html")
    
def Block(request,bid):
    blockdata=tbl_user.objects.get(id=bid)
    blockdata.user_status=1
    blockdata.save()
    return render(request,"Admin/UserList.html",{"msg":"Blocked"})
def Unblock(request,uid):
    unblockdata=tbl_user.objects.get(id=uid)
    unblockdata.user_status=2
    unblockdata.save()
    return render(request,"Admin/UserList.html",{"msg":"Unblocked"})






