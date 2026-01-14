from django.urls import path
from .views import main_page, catalog_page, contacts_page, help_page

urlpatterns = [
    path('', main_page, name="main_page"),
    path('catalog/', catalog_page, name="catalog_page"),
    path('contacts/', contacts_page, name="contacts_page"),
    path('help/', help_page, name="help_page"),
]