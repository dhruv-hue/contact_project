from django.shortcuts import render, redirect
from django.http import HttpResponse

def student(request):
    if request.method == "POST":
        return render(request, "1.html")
    return render(request, "2.html")


users = []

def register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip().lower()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "").strip()
        confirm_password = request.POST.get("confirmPassword", "").strip()

        if password != confirm_password:
            return HttpResponse("Passwords do not match")

        user = {
            'name': username,
            'email': email,
            'password': password
        }
        
        users.append(user)
        print("Users list:", users)
        return render(request, "login.html")

    return render(request, "register.html")


def login(request):
    if request.method == "POST":
        name1 = request.POST.get("username",'').strip().lower()
        password1 = request.POST.get("password",'').strip()

        print("Login attempt:", name1, password1)

        for usr in users:
            if usr['name'] == name1 and usr['password'] == password1:
                print("login successful")
                return render(request, "contact.html")

        print("login failed")
        return HttpResponse("wrong data")

    return render(request, 'login.html')


contacts = []  # global list for demo

def show(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        number = request.POST.get("number", "").strip()

        contact = {
            "name": name,
            "email": email,
            "number": number
        }
        contacts.append(contact)

        return render(request, "show.html", {"contacts": contacts})

    return render(request, "contact.html", {"contacts": contacts})