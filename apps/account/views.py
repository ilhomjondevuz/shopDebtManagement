from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordResetView, PasswordChangeView, PasswordChangeDoneView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods
from django.views.generic import CreateView, UpdateView

from .forms import LoginForm, RegisterForm, CustomPasswordChangeForm, ProfileChangeForm
from .models import User


@require_http_methods(["GET", "POST"])
def loginView(request):
    next_url = request.POST.get('next') or request.GET.get('next')

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user:
                login(request, user)
                messages.success(request, 'Login Successful')

                if next_url and url_has_allowed_host_and_scheme(
                    next_url,
                    allowed_hosts={request.get_host()}
                ):
                    return redirect(next_url)

                return redirect('home')

    else:
        form = LoginForm()

    return render(request, 'account/login.html', {'form': form})

@require_http_methods(["GET"])
def logoutView(request):
    previous_url = request.META.get('HTTP_REFERER')

    logout(request)
    messages.success(request, 'Logout Successful')

    if previous_url and url_has_allowed_host_and_scheme(
        previous_url,
        allowed_hosts={request.get_host()}
    ):
        return redirect(previous_url)

    return redirect('home')

class RegisterView(CreateView):
    http_method_names = ['post', 'get']
    form_class = RegisterForm
    template_name = 'account/register.html'

    def post(self, request, *args, **kwargs):
        form = RegisterForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Ro‘yxatdan o‘tish muvaffaqiyatli yakunlandi.")
            return redirect("login")

        return render(request, self.template_name, {"form": form})

    def get(self, request, *args, **kwargs):
        form = RegisterForm()
        return render(request, 'account/register.html', {'form': form})


class CustomPasswordResetView(PasswordResetView):
    template_name = 'account/password_reset_form.html'

    email_template_name = 'account/password_reset_email.txt'
    html_email_template_name = 'account/password_reset_email.html'
    subject_template_name = 'account/password_reset_subject.txt'

    success_url = reverse_lazy('password_reset_done')


class CustomPasswordChangeView(PasswordChangeView):
    form_class = CustomPasswordChangeForm
    template_name = 'account/password_change.html'
    success_url = reverse_lazy('password_change_done')


class CustomPasswordChangeDoneView(PasswordChangeDoneView):
    template_name = 'account/password_change_done.html'


class ProfileView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileChangeForm
    template_name = "accounts/profile.html"
    success_url = reverse_lazy("profile")

    def get_object(self, queryset=None):
        return self.request.user