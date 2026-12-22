from django.urls import path, reverse_lazy
from .views import CustomPasswordResetView, loginView, logoutView, RegisterView, CustomPasswordChangeView, \
    CustomPasswordChangeDoneView, ProfileView
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('login/', loginView, name='login'),
    path('logout/', logoutView, name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    # Email kiritish
    path(
        'password-reset/',
        CustomPasswordResetView.as_view(),
        name='password_reset'
    ),

    # Email yuborilgani haqida xabar
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='account/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    # Yangi parol kiritish
    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='account/password_reset_confirm.html',
            success_url=reverse_lazy('password_reset_complete')
        ),
        name='password_reset_confirm'
    ),

    # Parol muvaffaqiyatli o'zgartirilgani haqida xabar
    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='account/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
    path(
        'password-change/',
        CustomPasswordChangeView.as_view(),
        name='password_change'
    ),

    path(
        'password-change/done/',
        CustomPasswordChangeDoneView.as_view(),
        name='password_change_done'
    ),
    path("profile/", ProfileView.as_view(), name="profile"),
]