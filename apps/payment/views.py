from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from django.views.generic import ListView

from apps.debtor.models import Debtor
from .forms import PaymentForm
from .models import Payment


class PaymentHomeView(ListView):
    model = Payment
    context_object_name = 'payments'
    ordering = ['-createdAt']
    template_name = 'payment/home.html'

    def get_queryset(self):
        return Payment.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['paymentForm'] = PaymentForm()
        context['debtors'] = Debtor.objects.filter(isDebtor=True).order_by('fullname')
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
        paymentForm = PaymentForm(request.POST)
        if paymentForm.is_valid():
            amount = paymentForm.cleaned_data['amount']
            description = paymentForm.cleaned_data['description']
            if amount is None:
                messages.warning(
                    request,
                    "To'lov summasini kiriting"
                )
                return redirect('payment_home')
            Payment.objects.create(
                amount=amount,
                description=description,
                debtor=debtor
            )
            messages.success(
                request,
                'To\'lov muvaffaqiyatli qo\'shildi'
            )
        else:
            messages.error(
                request,
                'Kiritilgan ma\'lumotlarni tekshiring.'
            )
            return redirect('payment_home')
        return redirect('payment_home')