from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Contact, Group
# Create your views here.
def index(request):
    contacts = Contact.objects.all()
    # contacts = Contact.objects.order_by("name")
    # contacts = Contact.objects.order_by("-name")
    return render(request,"contact/list.html",{"contacts":contacts})

def practice(request):
    # new_contact = Contact.objects.create(name="Jahir", email="jahir@example.com", message="Hello from Jahir")
    # return HttpResponse(f"New Contact Created. ID = {new_contact.id}")
    
    # contact = Contact.objects.get(id=4)
    # return HttpResponse(f"Email = {contact.email}")
    
    # single_contact = Contact.objects.last()
    # contacts = Contact.objects.filter(name__contains="j")
    # contacts = Contact.objects.filter(email__contains="example.com")
    # contacts = Contact.objects.filter(id__lt=4)
    # data = contacts_to_list(contacts)
    # return JsonResponse(data, safe=False)
    # return JsonResponse({
    #     "id": single_contact.id,
    #     "name": single_contact.name,
    #     "email": single_contact.email,
    #     "message": single_contact.message,
    #     "created_at": single_contact.created_at,
    # })
    
    
    # try:
    #     jane = Contact.objects.get(id=5)
    #     jane.email = "jane@example.com"
    #     jane.save()
    #     return HttpResponse("Contact Updated Successfully.")
    # except Contact.DoesNotExist:
    #     return HttpResponse("Contact Not Found.")
    
    # Group.objects.create(name="Finance")
    # Group.objects.create(name="IT")
    # Group.objects.create(name="Support")
    # Group.objects.create(name="HR")
    # return HttpResponse("Groups Crceated")
    
    # contacts = Contact.objects.all()
    Contact.objects.update(group_id=2)
    return HttpResponse("Groups Updated")

def contacts_to_list(contacts):
    data = []
    for contact in contacts:
        data.append({
            "id": contact.id,
            "name": contact.name,
            "email": contact.email,
            "message": contact.message,
            # "group": contact.group.name if contact.group else None,
            "created_at": contact.created_at,
        })
    return data