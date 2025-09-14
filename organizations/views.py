from django.shortcuts import render
from .models import Organization

def index(request):
    orgs = Organization.objects.all()
    return render(request, "organizations/index.html", {"orgs": orgs})
