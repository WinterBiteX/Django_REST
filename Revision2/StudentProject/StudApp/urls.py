from django.conf.urls import url
from StudApp import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    url(r'^student_data/$',views.StudentAPI),
    url(r'^student_data/([0-9]+)/$',views.StudentAPI),
    url(r'^student_image/$',views.save_image)

] + static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
