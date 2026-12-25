from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q, Sum, Value, OuterRef, Subquery
from django.db.models.fields import DecimalField
from django.db.models.functions import Coalesce
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView

from apps.payment.models import Payment
from .models import Debtor
from apps.debt.models import Debt
from .forms import DebtorAddDebt, DebtorUpdateForm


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
                Q(fullname__icontains=search) |
                Q(phone__icontains=search) |
                Q(address__icontains=search)
            )

        # Telefon bo'yicha filter
        phone_filter = self.request.GET.get('phone', '')

        if phone_filter == 'yes':
            queryset = queryset.exclude(
                Q(phone__isnull=True) | Q(phone='')
            )
        elif phone_filter == 'no':
            queryset = queryset.filter(
                Q(phone__isnull=True) | Q(phone='')
            )

        # Umumiy qarzni hisoblash
        payment_subquery = Payment.objects.filter(
            debtor=OuterRef('pk')
        ).values('debtor').annotate(
            total_paid=Sum('amount')
        ).values('total_paid')

        queryset = queryset.annotate(
            total_debt=Coalesce(
                Sum('debts__amount'),
                Value(Decimal('0.00')),
                output_field=DecimalField(max_digits=14, decimal_places=2)
            ) - Coalesce(
                Subquery(
                    payment_subquery,
                    output_field=DecimalField(max_digits=14, decimal_places=2)
                ),
                Value(Decimal('0.00')),
                output_field=DecimalField(max_digits=14, decimal_places=2)
            )
        ).prefetch_related('debts', 'payments')

        return queryset.order_by('fullname')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['debt_form'] = DebtorAddDebt()
        context['search_query'] = self.request.GET.get('q', '')
        context['phone_filter'] = self.request.GET.get('phone', '')

        return context

    def post(self, request, *args, **kwargs):

        # Faqat login qilgan superuser qarz qo'sha oladi
        if not request.user.is_authenticated or not request.user.is_superuser:
            messages.error(
                request,
                "Sizda qarz qo'shish huquqi mavjud emas."
            )
            return redirect('debtor_list')

        debtor_id = request.POST.get('debtor_id')

        debtor = get_object_or_404(
            Debtor,
            pk=debtor_id,
            isDebtor=True
        )

        form = DebtorAddDebt(request.POST)

        if form.is_valid():
            amount = form.cleaned_data['amount']
            description = form.cleaned_data['description']

            if amount is None:
                messages.warning(
                    request,
                    "Summa'ni kiriting."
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
            messages.error(
                request,
                "Kiritilgan ma'lumotlarni tekshiring."
            )

        return redirect('debtor_list')

class DebtorUpdateView(LoginRequiredMixin, UserPassesTestMixin,
                       SuccessMessageMixin, UpdateView):
    model = Debtor
    form_class = DebtorUpdateForm
    template_name = 'debtor/debtor_form.html'
    success_url = reverse_lazy('debtor_list')
    success_message = "Ma'lumotlar yangilandi."

    def test_func(self):
        return self.request.user.is_superuser