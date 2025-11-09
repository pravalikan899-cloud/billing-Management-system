from django.shortcuts import render, redirect
from .models import Client, Invoice, InvoiceItem, Contact

def home(request):
    total_clients = Client.objects.count()
    total_invoices = Invoice.objects.count()
    total_amount = sum(invoice.total_amount for invoice in Invoice.objects.all())
    return render(request, 'home.html', {
        'total_clients': total_clients,
        'total_invoices': total_invoices,
        'total_amount': total_amount,
    })

def clients(request):
    data = Client.objects.all()
    return render(request, 'clients.html', {'clients': data})

def invoices(request):
    data = Invoice.objects.all()
    return render(request, 'invoices.html', {'invoices': data})

def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            message=request.POST['message']
        )
        return redirect('contact')
    return render(request, 'contact.html')

# Create your views here.
