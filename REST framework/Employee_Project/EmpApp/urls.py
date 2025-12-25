from django.conf.urls import url
from EmpApp import views


urlpatterns = [
    url(r'^emp_data/$',views.EmployeeAPI),
    url(r'^emp_data/([0-9]+)/$',views.EmployeeAPI),
    url(r'^job_data/$',views.JobAPI),
    url(r'^job_data/([0-9]+)/$',views.JobAPI),
]
