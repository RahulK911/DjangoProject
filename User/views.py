from django.shortcuts import render
from Admin.models import *
from Guest.models import *
from User.models import *
from django.conf import settings

#ml import
import numpy as np
import tensorflow as tf
from keras.preprocessing import image
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
import os



def homepage(request):
    return render(request,"User/Homepage.html")

def myprofile(request):
    Userdata = tbl_user.objects.get(id=request.session['uid'])
    return render(request,"User/MyProfile.html",{'Userdata':Userdata})

def editprofile(request):
    editdata=tbl_user.objects.get(id=request.session['uid'])
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        editdata.user_name=name
        editdata.user_email=email
        editdata.user_contact=contact
        editdata.user_address=address
        editdata.save()
        return render(request,"User/EditProfile.html",{"msg":"Data Updated"})
    else:
        return render(request,"User/EditProfile.html",{"editdata":editdata})

def changepassword(request):
    userdata=tbl_user.objects.get(id=request.session['uid'])
    if request.method == "POST":
        oldpassword=request.POST.get("oldpass")
        newpassword=request.POST.get("newpass")
        retypepassword=request.POST.get("repass")
        password=userdata.user_password
        if password == oldpassword:
            if newpassword == retypepassword:
                userdata.user_password=retypepassword
                userdata.save()
                return render(request,"User/ChangePassword.html",{'msg':"Password Upadated"})
            else:
                return render(request,"User/ChangePassword.html",{'msg':"Password Mismatched"})
        else:
            return render(request,"User/ChangePassword.html",{'msg':"Enter Correct Password"})
    else:
        return render(request,"User/ChangePassword.html")
    
def complaint(request):
    user=tbl_user.objects.get(id=request.session['uid'])
    if request.method == "POST":
        title=request.POST.get("title_txt")
        content=request.POST.get("content_txta")
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,user_id=user)
        return render(request,"User/Complaint.html",{"msg":"Updated"})
    else:
        return render(request,"User/Complaint.html")
    
def viewcomplaint(request):
    viewcomplaint=tbl_complaint.objects.all()
    return render(request,"User/ViewComplaint.html",{'complaint':viewcomplaint})

#model Loading
model = tf.keras.models.load_model("ML_Model/Pneumonia_Model.h5")

def predict_pneumonia(img_path, model):

    # Load image
    img = image.load_img(img_path, target_size=(224, 224), color_mode='rgb')
    
    # Convert to array
    img_array = image.img_to_array(img)
    
    # Expand dims for batch
    img_array = np.expand_dims(img_array, axis=0)
    
    # Preprocess for MobileNetV2
    img_array = preprocess_input(img_array)
    
    # Prediction
    prediction = model.predict(img_array)[0][0]
    
    # Output
    if prediction > 0.5:
        print(f"🫁 Pneumonia Detected (Confidence: {prediction*100:.2f}%)")
    else:
        print(f"✅ Normal Chest X-ray (Confidence: {(1-prediction)*100:.2f}%)")
    
    return prediction

def CheckPneumonia(request):
    prediction = None
    if request.method == 'POST' and request.FILES.get('image'):
        image_file = request.FILES['image']
        image_path = os.path.join(settings.MEDIA_ROOT, image_file.name)
        
        # Save the uploaded file to disk
        with open(image_path, 'wb+') as destination:
            for chunk in image_file.chunks():
                destination.write(chunk)

        prediction = predict_pneumonia(image_path,model)
        # if prediction>0.5:
        if prediction > 0.5:
            result="🫁 Pneumonia Detected (Confidence: ",prediction*100,"%"
        else:
            result="✅ Normal Chest X-ray (Confidence: ",(1-prediction)*100,"%"

        # print(prediction)
        return render(request, "User/CheckPneumonia.html", {'prediction': prediction,'result':result})
    else:
        return render(request,'User/CheckPneumonia.html')