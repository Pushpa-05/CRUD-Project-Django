from django.shortcuts import render, redirect
from .models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.views.decorators.cache import never_cache


@never_cache
def log(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        data = User.objects.filter(email=email).first()

        if data:
            if check_password(password, data.password):
                request.session['name'] = data.name
                request.session['user_id'] = data.id
                return redirect('home')
            else:
                messages.error(request, "Invalid Email and Password")
        else:
            messages.error(request, "User Not Found")

    return render(request, "login.html")


def sign(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        User.objects.create(
            name=name,
            email=email,
            phone=phone,
            password=make_password(password)
        )

        messages.success(request, "Signup successful. Please login.")
        return redirect('login')
    return render(request, "signup.html")


@never_cache
def home(request):

    n = request.session.get('name')

    if not n:
        return redirect('login')

    users = User.objects.all()

    return render(
        request,
        'home.html',
        {
            "user": n,
            "users": users
        }
    )


# EDIT
def edit_user(request, id):

    user = User.objects.get(id=id)

    if request.method == "POST":

        user.name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')
        password = request.POST.get('password')

        if password:
            user.password = make_password(password)

        user.save()

        messages.success(request, "User updated successfully")

        return redirect('home')

    return render(
        request,
        'edit.html',
        {
            "user": user
        }
    )


# DELETE
def delete_user(request, id):

    user = User.objects.get(id=id)
    user.delete()

    messages.success(request, "User deleted successfully")

    return redirect('home')


def logout(request):
    request.session.flush()
    return redirect('login')