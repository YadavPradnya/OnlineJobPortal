from .import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path("",views.home,name='home'),
    path("user_registration/",views.user_registration, name="user_registration"),
    path("user_login/", views.user_login, name="user_login"),
    path("recruiter_login/", views.recruite_login, name="recruiter_login" ),
    path("joblist/",views.joblist,name="joblist"),
    path("recruiter_home/",views.recruiter_home, name="recruiter_home"),
    path ("recruiter_registration/",views.recruiter_registration, name="recruiter_registration"),
    path("adminhome/",views.admin_home,name="admin_home"),
    path("view_users/", views.view_users, name="view_users"),
    path("admin_login/", views.admin_login, name="admin_login"),
    path("delete_user/<int:pid>",views.delete_user,name="delete_user"),
    path("recruiter/pending/",views.recruiter_pending,name="recruiter_pending"),
    path("recruiter/accepted/",views.recruiter_accepted,name="recruiter_accepted"),
    path("recruiter/rejected/",views.recruiter_rejected,name="recruiter_rejected"),
    path("recruiter/all/",views.recruiter_all,name="recruiter_all"),
    path("delete_recruiter<int:pid>",views.delete_recruiter,name="delete_recruiter"),
    path("change_status/<int:pid>",views.change_status,name="change_status"),
    path("changepass/", views.change_password, name="changepass"),
    path("recruiter_navbar",views.recruiter_navbar, name="recruiter_navbar"),
    path("add_job/",views.add_job,name="add_job"),
    path("userhome/", views.user_home, name="userhome"),
    path("edit_jobdetail/<int:pid>/",views.edit_jobdetail,name="edit_jobdetail"),
    path("delete_jobdetail/<int:pid>",views.delete_jobdetail, name="delete_jobdetail"),
    path("change_companylogo/<int:pid>",views.change_companylogo, name="change_companylogo"),
    path("latest_job/",views.latest_job, name="latest_job"),
    path("navbar/", views.navbar, name="navbar"),
    path("user_latestjob/", views.user_latestjob, name="user_latestjob"),
    path("jobdetail/<int:pid>/",views.job_detail,name="jobdetail"),
    path("applyforjob/<int:pid>/",views.applyforjob,name="applyforjob"),
    path("applied_candidate/",views.applied_candidate,name="applied_candidate")


   
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)