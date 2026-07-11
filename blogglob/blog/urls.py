from django.urls import path

from . import views

urlpatterns = [
    path("", views.blog_list, name="blog_list"),
    path("create/", views.blog_create, name="blog_create"),
    path("<int:blog_id>/edit/", views.blod_edit, name="blog_edit"),
    path("<int:blog_id>/delete/", views.blog_delete, name="blog_delete"),
    path("register/", views.user_register, name="register"),
]
