from django.urls import path
from .views import add_person, capture_page, home, person_list, save_captured_photo, video_feed

urlpatterns = [
    path("", home, name="home"),
    path("video/", video_feed, name="video"),
    path("add/", add_person, name="add_person"),
    path("list/", person_list, name="person_list"),
    path("capture/", capture_page, name="capture"),
    path("save_capture/", save_captured_photo, name="save_capture"),

]
