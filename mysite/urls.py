from django.contrib import admin
from django.urls import include, path

from polls import views as polls_views

urlpatterns = [
    path("polls/", include("polls.urls")),
    path("api/hello/", polls_views.hello),
    path("admin/", admin.site.urls),
]
