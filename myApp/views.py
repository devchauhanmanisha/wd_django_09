from django.http import HttpResponse
from django.shortcuts import render
from course.models import Courses

def home(request):
    #return HttpResponse("This is the first response we are sending.")
    #return render(request, "index.html")
    data = {
        'name' : "Anil",
        'email' : "anil@gmail.com",
        'age' : 10,
        'contact' : [9874563701,7865432190]

    }
    return render(request, "index.html", {'person':data})

def about(request):
    #return HttpResponse("This is the first response we are sending.")
    return render(request, "about.html")

def contact(request):
    
    data = {}
    try: 
        if request.method == 'POST':
            email = request.POST.get('email')
            address1 = request.POST.get('address1')

            data = {
                'email':email,
                'address1':address1
            }
    except:
        pass 
    
    return render(request, "contact.html", {'output' :data})

def course(request, cid):
    return HttpResponse(cid)

def courses(request):
    course = Courses.objects.all().order_by('-course_title')

    data = {
        'course_deatils' : course
    }

    return render(request, "courses.html", {'all_data': data})