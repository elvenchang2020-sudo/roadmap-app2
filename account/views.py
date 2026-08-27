from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.views import View

class LoginView(View):
    def get(self, request):
        form = AuthenticationForm()
        return render(
            request,
            "account/login.html",
            {"form": form}
        )
    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("anime_log:user_home", user_id=user.pk)
        return render(
            request,
            "account/login.html",
            {"form": form}
        )


class SignupView(View):
    def get(self, request):
        form = UserCreationForm()
        return render(
            request,
            "account/signup.html",
            {"form": form}
        )
    def post(self, request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("anime_log:user_home", user_id=user.pk)
        return render(
            request,
            "account/signup.html",
            {"form": form}
        )


class LogoutView(View):
    def post(self, request):
        logout(request)
        return redirect("account:login")
