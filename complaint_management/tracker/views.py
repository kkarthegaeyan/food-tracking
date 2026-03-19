from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Complaint
from .forms import ComplaintForm

def index(request):
    complaints = Complaint.objects.all()
    return render(request, 'index.html', {'complaints': complaints})

def add_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = ComplaintForm()

    return render(request, 'add_complaint.html', {'form': form})

def mark_resolved(request, id):
    complaint = Complaint.objects.get(id=id)
    complaint.status = "Resolved"
    complaint.save()
    return redirect('/')