from django.shortcuts import render
from .models import LearningJourney, AboutMe

# Homepage: Learning Journey
def index(request):
    # Get all journey steps from the database
    journeys = LearningJourney.objects.all()
    return render(request, 'twJourney/index.html', {'journeys': journeys})

# About Me page
def about_me(request):
    # Get the first profile (you can only have one for now)
    profile = AboutMe.objects.first()
    return render(request, 'twJourney/aboutMe.html', {'profile': profile})
