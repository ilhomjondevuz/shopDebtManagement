from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('debtors/', include('apps.debtor.urls')),
    path('', include('apps.debt.urls')),
    path('payments/', include('apps.payment.urls')),
    path('accounts/', include('apps.account.urls')),
    path('shopping/', include('apps.shopping.urls')),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)