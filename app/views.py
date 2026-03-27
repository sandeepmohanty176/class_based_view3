from django.shortcuts import render
from django.views.generic import ListView,DetailView
from app.models import *

# Create your views here.

class Schoollist(ListView):
    model=School
    context_object_name='schools'

class SchoolDetails(DetailView):
    model=School
    context_object_name='schoolobject'