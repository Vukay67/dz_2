from django.shortcuts import render

def main_page(request):
    return render(request, "main_page.html", {})

def catalog_page(request):
    return render(request, "catalog_page.html", {})

def contacts_page(request):
    return render(request, "contacts_page.html", {})

def help_page(request):
    return render(request, "help_page.html", {})