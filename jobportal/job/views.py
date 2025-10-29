from django.shortcuts import render, redirect
from django.contrib import messages
from .models import StudentUser
from .models import  Recruiter
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login 
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from .models import *
from datetime import date
from decimal import Decimal
# from django.contrib.auth.models import Register





def user_registration(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        number = request.POST.get("number")
        gender = request.POST.get("gender")
        password = request.POST.get("password")
        image = request.FILES.get("image")

    
        user = User.objects.create_user(username=email, email=email, password=password)

      
        student = StudentUser.objects.create(
            user=user,
            name=name,
            email=email,
            number=number,
            gender=gender,
            password=password,
            image=image,
        )
        student.save()

        return redirect("home") 

    return render(request, "user_registration.html")


def user_login(request):
    if request.method == "POST":
        email = request.POST.get("login_email")
        password = request.POST.get("login_password")

        user = authenticate(request,username=email,password=password)
        if user is not None:
           login(request,user)
           messages.success(request,"Login successful")
           return redirect("userhome")
        else:
           messages.error(request,"Invalid email or password")
           return redirect("user_login")
    return render(request,"user_login.html")
    

def recruiter_registration(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        company = request.POST.get("company")
        status = request.POST.get("status", "pending")
        gender = request.POST.get("gender")
        password = request.POST.get("password")
        file = request.FILES.get("file")

        user = User.objects.create_user(username=email, email=email, password=password)

      
        recruiter = Recruiter.objects.create(
            user=user,
            name=name,
            email=email,
            mobile=mobile,
            company=company,
            status="pending",
            gender=gender,
            password=password,
            file=file,
        )
        recruiter.save()

        return redirect("home") 

    return render(request, "recruiter_registration.html")


def recruite_login(request):
    if request.method == "POST":
        email = request.POST.get("login_email")
        password = request.POST.get("login_password")

        user=authenticate(request,username=email, password=password)

        if user is not None:
            login(request,user)
            messages.success(request,"Login Successful")
            return redirect("recruiter_home")
        else:
            messages.error(request,"Invalid email or Password")
            return redirect("recruiter_login")
        
    return render(request,"recruiter_login.html")
   
    
   
def home(request):
    jobs = Jobs.objects.all()  # or filter for latest jobs
    return render(request, 'home.html', {'job': jobs})

def recruiter_home(request):
    if not request.user.is_authenticated:
        return redirect("recruiter_login")

    recruiter = Recruiter.objects.get(user=request.user)
    error = ""

    if request.method == "POST":
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        gender = request.POST.get('gender')

        recruiter.mobile = mobile
        recruiter.gender = gender

        recruiter.name = name
        recruiter.user.save()

        if 'image' in request.FILES:
            recruiter.image = request.FILES['image']

        try:
            recruiter.save()  
            error = "no"
        except Exception as e:
            print("Error while saving recruiter:", e)
            error = "yes"

    context = {'recruiter': recruiter, 'error': error}
    return render(request, 'recruiter_home.html', context)


def add_job(request):
    if request.method == "POST":
        jobtitle = request.POST.get("jobtitle")
        startdate = request.POST.get("startdate")
        enddate = request.POST.get("enddate")
        salary = request.POST.get("salary")
        logo = request.FILES.get("logo")
        experience = request.POST.get("experience")
        location = request.POST.get("location")
        skills = request.POST.get("skills")
        description = request.POST.get("description")
        user = request.user
        recruiter = Recruiter.objects.get(user=user)

        if salary:
            salary = salary.replace(",","")
            try:
                salary = Decimal(salary)
            except:
                salary = None

        jobs = Jobs.objects.create(
            title = jobtitle,
            start_date = startdate,
            end_date = enddate,
            salary = salary,
            image = logo,
            experience = experience,
            location = location,
            skills = skills,
            description = description,
            recruiter = recruiter,
            creationdate=date.today(),
        )
        jobs.save()
        return redirect("joblist")
    return render(request, 'add_job.html')

    
def joblist(request):
    if not request.user.is_authenticated:
        return redirect("recruiter_login")
    
    user = request.user
    recruiter = Recruiter.objects.get(user=user)
    jobs = Jobs.objects.filter(recruiter=recruiter)  

   
    context = {'job': jobs}

    return render(request, 'joblist.html', context)

   
   


    


def admin_home(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    return render(request, "admin_home.html")

  
def admin_login(request):
    next_url = request.GET.get("next") or request.POST.get("next")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(next_url if next_url else "admin_home")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "admin_login.html")

         

  
   
   
def recruiter_pending(request):
    recruiters = Recruiter.objects.filter(status="pending")
    # quick debug print to terminal where runserver runs:
    print("Pending recruiters count:", recruiters.count())
    return render(request, "recruiter_pending.html", {"data": recruiters})
   
def recruiter_accepted(request):
    # if not request.user.is_authenticated:
    #     return redirect("admin_login")
    recruiters = Recruiter.objects.filter(status = "Accept")
    print("Accepted recruiters count:", recruiters.count())
    return render(request,'recruiter_accepted.html',{"data":recruiters})
   
def recruiter_rejected(request):
    # if not request.user.is_authenticated:
    #     return redirect("admin_login")
    recruiters = Recruiter.objects.filter(status="Reject")
    print("Rejected recruiters count:",recruiters.count())
    return render(request,'recruiter_rejected.html',{"data":recruiters})
   
def recruiter_all(request):
    # if not request.user.is_authnticated:
    #     return redirect("admin_login")
    recruiters = Recruiter.objects.all()
    print("All recruiters count:",recruiters.count() )
    return render(request,'recruiter_all.html',{"data":recruiters})
   

def view_users(request):
    # if not request.user.is_authenticated:
    #     return redirect('view_users')
    data = StudentUser.objects.all()
    d = {'data' : data}
    return render(request, 'view_users.html', d)

def delete_user(request, pid):
    student = User.objects.get(id=pid)
    student.delete()
    return redirect('view_users')

def delete_recruiter(request,pid):
    recruiter = User.objects.get(id=pid)
    recruiter.delete()
    return redirect("recruiter_all")



def change_status(request, pid):
    # if not request.user.is_authenticated:
    #     return redirect("admin_login")
    error=""
    recruiter = Recruiter.objects.get(id=pid)
    if request.method == "POST":
        status = request.POST['status']
        recruiter.status=status
        try:
            recruiter.save()
            error="No"
        except:
            error="yes"
    d={'recruiter':recruiter, 'error':error} 
    return render(request,'change_status.html',d)

@login_required
def change_password(request):
    if request.method == "POST":
        cp = request.POST.get("currentpassword")
        np = request.POST.get("newpassword")
        cnp = request.POST.get("confirmpassword")
        user = request.user

        if not user.check_password(cp):
            messages.error(request, "Current password is incorrect!")
            return redirect("changepass")

        if np != cnp:
            messages.error(request, "New passwords do not match!")
            return redirect("changepass")

        user.set_password(np)
        user.save()
        update_session_auth_hash(request, user)  # keep user logged in
        messages.success(request, "Password changed successfully!")
        return redirect("admin_home")

    return render(request, "change_password.html")

def recruiter_navbar(request):
    return render(request, 'recruiter_navigation.html')

def navbar(request):
    return render(request, "navbar.html")



def user_home(request):
    if not request.user.is_authenticated:
       return redirect("user_login")
    student, created = StudentUser.objects.get_or_create(user=request.user)
    error = ""

    if request.method == "POST":
        name = request.POST.get("name")
        number = request.POST.get("number")
        gender = request.POST.get("gender")

        student.name = name
        student.number = number
        student.gender = gender
     
       

        if 'image' in request.FILES:
            student.image = request.FILES['image']

        try:
            student.save()
            error = "no"
        except Exception as e:
            print("Error while saving recruiter:", e)
            error = "yes"
        
    context = {'student':student, 'error':error}
    return render(request, 'user_home.html', context)
    







def edit_jobdetail(request,pid):
    if not request.user.is_authenticated:
        return redirect("recruiter_login")
    job = Jobs.objects.get(id=pid)

    if request.method == "POST":
        job.title = request.POST.get("jobtitle")
        job.start_date = request.POST.get("startdate")
        job.end_date = request.POST.get("enddate")
        job.salary = request.POST.get("salary")
        job.experience = request.POST.get("experience")
        job.skills = request.POST.get("skills")
        job.description = request.POST.get("description")

        if request.FILES.get("logo"):
            job.image = request.FILES.get("logo")

        job.save()
        return redirect("joblist")
    return render(request, "edit_jobdetail.html", {"job": job})

def delete_jobdetail(request,pid):
    if not request.user.is_authenticated:
        return redirect("recruiter_login")
    job = Jobs.objects.get(id=pid)

    job.delete()
    return redirect("joblist")


def change_companylogo(request,pid):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    error=""
    job = Jobs.objects.get(id=pid)
    if request.method == "POST":
        cl = request.FILES['logo']
        job.image = cl
        try:
            job.save()
            error = "no"
        except:
            error = "yes"
    d = {"error":error,"job":job}
    return  render(request,"change_companylogo.html",d)

def latest_job(request):
    job = Jobs.objects.all().order_by('-start_date')
    d = {'job':job}
    return render(request, 'latest_job.html',d)

def user_latestjob(request):
    job = Jobs.objects.all().order_by('-start_date')
    user = request.user
    student = StudentUser.objects.get(user=user)
    data = Apply.objects.filter(student=student)
    li = []
    for i in data:
        li.append(i.job.id)

    d = {'job':job,'li':li}
    return render(request, 'user_latestjob.html',d)

def job_detail(request,pid):
    job = Jobs.objects.get(id=pid)
    d = {'job':job}
    return render(request, 'job_detail.html',d)

def applyforjob(request, pid):
    if not request.user.is_authenticated:
        return redirect('user_login')

    error = ""
    user = request.user
    student = StudentUser.objects.get(user=user)
    job = Jobs.objects.get(id=pid)

    today = date.today()
    end = job.end_date
    start = job.start_date

    if hasattr(end, 'date'):
        end = end.date()
    if hasattr(start, 'date'):
        start = start.date()

    if end < today:
        error = "close"
    elif start > today:
        error = "notopen"
    else:
        if request.method == "POST":
            r = request.FILES.get('resume')
            if r:
                Apply.objects.create(
                    job=job,
                    student=student,
                    resume=r,
                    applydate=date.today()
                )
                error = "done"

    d = {'error': error}
    return render(request, 'applyforjob.html', d)


def applied_candidate(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')

    # Try to get the logged-in recruiter object
    try:
        recruiter = Recruiter.objects.get(user=request.user)
    except Recruiter.DoesNotExist:
        messages.error(request, "Recruiter account not found.")
        return redirect('recruiter_login')

    # Get all Apply objects where the job belongs to this recruiter
    job_applications = Apply.objects.filter(job__recruiter=recruiter).select_related('job', 'student', 'student__user')

    context = {"job_applications": job_applications}
    return render(request, 'applied_candidate.html', context)
