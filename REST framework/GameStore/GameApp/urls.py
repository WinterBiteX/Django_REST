from django.conf.urls import url
from GameApp import views

urlpatterns = [
    url(r'^game_data/$',views.GameAPI),
    url(r'^game_data/([0-9]+)/$',views.GameAPI)
]
