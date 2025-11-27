from django.shortcuts import render
from django.http import HttpResponse

from myapp.models import Item
# Create your views here.

def index(request):

    #getting data from database
    item_list = Item.objects.all()

    #creating a context dictionary to pass the data to template
    context = {'item_list' : item_list}
    # Rendering the template with the context data
    return render(request, "myapp/index.html", context) 

def details(request, id):
    item = Item.objects.get(id = id)
    context = {'item' : item}
    return render(request, "myapp/detail.html", context)
    # return HttpResponse(f"This is my detail view for id: {item}")

def item(request):
    return HttpResponse("This is my Item")