from django.urls import path
from .views import main_page, catalog_page, contacts_page, error_page

urlpatterns = [
    path('', main_page, name="main_page"),
    path('catalog/', catalog_page, name="catalog_page"),
    path('contacts/', contacts_page, name="contacts_page"),
    path('error/',error_page, name="error_page")
]
