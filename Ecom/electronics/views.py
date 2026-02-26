from django.http import HttpResponseRedirect
from django.shortcuts import render
from .models import Product
from .forms import ProductForm


def home(request):
    if request.method == 'POST':
        fm = ProductForm(request.POST, request.FILES)
        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect('/')
    else:
        fm = ProductForm()

    prod = Product.objects.all()
    return render(request, 'electronics/home.html', {'prod': prod, "form": fm})


def update_data(request, id):
    pi = Product.objects.get(pk=id)

    if request.method == 'POST':
        fm = ProductForm(request.POST, request.FILES, instance=pi)
        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect('/')
    else:
        fm = ProductForm(instance=pi)

    return render(request, 'electronics/update.html', {'form': fm})


def delete_data(request, id):
    if request.method == 'POST':
        try:
            pi = Product.objects.get(pk=id)
            pi.delete()
        except Product.DoesNotExist:
            pass
    return HttpResponseRedirect('/')


def mobiles(request):
    products = Product.objects.filter(category='mobile')
    return render(request, 'electronics/mobiles.html', {'products': products})


def laptops(request):
    products = Product.objects.filter(category='laptop')
    return render(request, 'electronics/laptops.html', {'products': products})
