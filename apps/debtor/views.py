from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView

from .models import Debtor
from apps.debt.models import Debt
from .forms import DebtorAddDebt


class DebtorListView(ListView):
    model = Debtor
    template_name = 'debtor/debtor_list.html'
    context_object_name = 'debtor_list'

    def get_queryset(self):
        queryset = Debtor.objects.filter(isDebtor=True)

        # Qidirish
        search = self.request.GET.get('q', '').strip()

        if search:
            queryset = queryset.filter(
                fullname__icontains=search
            ) | queryset.filter(
                phone__icontains=search
            ) | queryset.filter(
                address__icontains=search
            )

        # Telefon bo'yicha filter
        phone_filter = self.request.GET.get('phone', '')

        if phone_filter == 'yes':
            queryset = queryset.exclude(phone__isnull=True).exclude(phone='')

        elif phone_filter == 'no':
            queryset = queryset.filter(phone__isnull=True) | queryset.filter(phone='')

        return queryset.distinct().order_by('fullname')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['debt_form'] = DebtorAddDebt()
        context['search_query'] = self.request.GET.get('q', '')
        context['phone_filter'] = self.request.GET.get('phone', '')
        return context

    def post(self, request, *args, **kwargs):

        # Faqat superuser qarz qo'sha oladi
        if not request.user.is_authenticated or not request.user.is_superuser:
            messages.error(request, "Sizda qarz qo'shish huquqi mavjud emas.")
            return redirect('debtor_list')

        debtor_id = request.POST.get('debtor_id')
        debtor = get_object_or_404(Debtor, pk=debtor_id)

        form = DebtorAddDebt(request.POST)

        if form.is_valid():
            amount = form.cleaned_data['amount']
            description = form.cleaned_data['description']

            if amount is None and not description.strip():
                messages.warning(
                    request,
                    "Summa yoki izohdan kamida bittasini kiriting."
                )
                return redirect('debtor_list')

            Debt.objects.create(
                debtor=debtor,
                amount=amount if amount is not None else Decimal('0.00'),
                description=description
            )

            messages.success(
                request,
                f"{debtor.fullname} uchun qarz muvaffaqiyatli qo'shildi."
            )
        else:
            messages.error(request, "Kiritilgan ma'lumotlarni tekshiring.")

        return redirect('debtor_list')