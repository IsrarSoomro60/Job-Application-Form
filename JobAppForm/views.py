from django.shortcuts import render
from .forms import JobForm

# Create your views here.
def index(request):
    form = JobForm()
    return render(request, 'JobAppForm/index.html', {'form': form})