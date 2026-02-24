from django.shortcuts import render
from .forms import register_form
from django.http import HttpResponse
from .models import register_model

# Create your views here.
def register_view(request):
    if request.method=="POST":
        form=register_form(request.POST)
        if form.is_valid():
            fname=request.POST.get("first_name")
            lname=request.POST.get("last_name")
            uname=request.POST.get("username")
            email=request.POST.get("email")
            data=register_model(

                first_name=fname,
                last_name=lname,
                username=uname,
                email=email,

            )
            data.save()
            return HttpResponse("data saved")
        else:
            return HttpResponse("invalid")

    else:
        form=register_form()
        return render(request,'reg.html',{'form':form})

def display(request):
    form=register_model.objects.all()
    obj={
        'form':form
    }
    return render(request,'display.html',obj)

