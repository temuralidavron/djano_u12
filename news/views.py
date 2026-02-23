from django.shortcuts import render, redirect
from .models import News
# Create your views here.
def get_new(request):
    news=News.objects.all()
    context={
        'news':news
    }
    print("nima gapp ")
    return render(request,"new/list.html",context)



# create news

def create_new(request):
    if request.method=='POST':
        title=request.POST.get('title')
        description=request.POST.get('description')
        if title and description:
            News.objects.create(
                title=title,
                description=description
            )
            return redirect("new-list")

    return render(request,"new/create.html")
