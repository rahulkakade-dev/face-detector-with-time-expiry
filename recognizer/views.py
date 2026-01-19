from django.shortcuts import render, redirect
from django.http import StreamingHttpResponse
from .camera import VideoCamera

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')

def home(request):
    return render(request, "camera.html")

def video_feed(request):
    return StreamingHttpResponse(gen(VideoCamera()),
        content_type='multipart/x-mixed-replace; boundary=frame')

from .forms import PersonLogForm

def add_person(request):
    if request.method == "POST":
        form = PersonLogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("person_list")
    else:
        form = PersonLogForm()

    return render(request, "add_person.html", {"form": form})

from django.utils import timezone
from datetime import timedelta
from .models import PersonLog

def person_list(request):
    persons = PersonLog.objects.all().order_by('-created_at')

    now = timezone.now()
    data = []

    for p in persons:
        expire_time = p.created_at + timedelta(minutes=p.allowed_minutes)
        remaining = (expire_time - now).total_seconds()

        data.append({
            "person": p,
            "expired": remaining <= 0,
            "remaining_seconds": max(0, int(remaining))
        })

    return render(request, "person_list.html", {"data": data})

import base64
from django.core.files.base import ContentFile
from django.shortcuts import render, redirect
from .models import PersonLog
from .forms import PersonLogForm

def capture_page(request):
    return render(request, "capture.html")


def save_captured_photo(request):
    if request.method == "POST":
        image_data = request.POST.get("image")

        format, imgstr = image_data.split(';base64,')
        ext = format.split('/')[-1]
        name = request.POST.get('name')

        photo_file = ContentFile(base64.b64decode(imgstr), name=f"{name}.{ext}")

        form = PersonLogForm(request.POST, request.FILES)
        person = form.save(commit=False)
        person.photo = photo_file
        person.save()

        return redirect("person_list")
