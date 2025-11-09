from django.contrib import admin
from .models import Client, Invoice, InvoiceItem, Contact

admin.site.register(Client)
admin.site.register(Invoice)
admin.site.register(InvoiceItem)
admin.site.register(Contact)


# Register your models here.
