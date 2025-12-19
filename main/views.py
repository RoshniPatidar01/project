from django.shortcuts import render, redirect
from .models import Project, Client, Contact, Newsletter


def home(request):
    projects = Project.objects.all()
    clients = Client.objects.all()
    return render(request, 'home.html', {
        'projects': projects,
        'clients': clients,
    })


def contact_submit(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        city = request.POST.get('city')

        Contact.objects.create(
            full_name=full_name,
            email=email,
            mobile=mobile,
            city=city
        )
        return redirect('home')
    return redirect('home')


def newsletter_subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            Newsletter.objects.get_or_create(email=email)
        return redirect('home')
    return redirect('home')
