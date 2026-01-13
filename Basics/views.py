from django.shortcuts import render

# Create your views here.

def Sum(request):
    if request.method == "POST":
        a = int(request.POST.get('txt_number1'))
        b = int(request.POST.get('txt_number2'))
        c = a + b
        return render(request,"Basics/Sum.html",{'Sum':c})
    else:
        return render(request,"Basics/Sum.html")


def Calculator(request):
    if request.method == "POST":
        a= request.POST.get("txt_num1")
        b= request.POST.get("txt_num2")
        btn = request.POST.get("btn_submit")
        if btn == "+":
            c = int(a)+int(b)
        elif btn == "-":
            c= int(a) - int(b)
        elif btn == "*":
            c= int(a) * int(b)
        elif btn == "/":
            c= int(a) / int(b)
        return render(request,"Basics/Calculator.html",{"Add":c})
    else:
        return render(request,"Basics/Calculator.html")



def Largest(request):
    if request.method == "POST":
        a = int(request.POST.get("txt_number1"))
        b = int(request.POST.get("txt_number2"))
        if a>b:
            largest=a 
        else:
            largest=b
        return render(request,"Basics/Largest.html",{"largest":largest})
    else:
        return render(request,"Basics/Largest.html")
    
def form(request):
    if request.method  == "POST":
        fname=request.POST.get("txt_fname")
        lname=request.POST.get("txt_lname")
        gender=request.POST.get("gender")
        martial=request.POST.get("martial")
        sel_dept=request.POST.get("sel_dept")
        salary=int(request.POST.get("salary"))

        if gender == "Male":
            name = 'Mr ' + fname + ' '+ lname
        elif gender == "Female" and martial == "Single":
            name = "Ms " + fname + ' ' + lname
        elif gender == "Female" and martial == "Married":
            name = "Mrs " + fname + ' ' + lname

        if salary >= 10000:
            TA = salary*.4
            DA = salary*.35
            HRA= salary*.3
            LIC= salary*.25
            PF = salary*.20
        elif 5000<=salary<10000:
            TA = salary*.35
            DA = salary*.30
            HRA= salary*.25
            LIC= salary*.20
            PF = salary*.15
        elif 5000>=salary:
            TA = salary*.30
            DA = salary*.25
            HRA= salary*.20
            LIC= salary*.15
            PF = salary*.1

        deduction=LIC+PF
        net_amount=salary+TA+DA+HRA-(LIC+PF)
            
    

        return render(request,"Basics/form.html",{'name':name,'gender':gender,"martial":martial,'salary':salary,'department':sel_dept,'TA':TA,'DA':DA,'HRA':HRA,'LIC':LIC,'PF':PF,'deduction':deduction,'net_amount':net_amount})


    else:
        return render(request,"Basics/form.html")