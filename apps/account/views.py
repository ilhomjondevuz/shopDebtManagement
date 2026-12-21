from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods

from .forms import LoginForm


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