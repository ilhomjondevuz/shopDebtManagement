from datetime import timedelta
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Sum
from django.db.models.functions import TruncDate
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.generic import TemplateView

from apps.debtor.models import Debtor
from apps.debt.models import Debt
from apps.payment.models import Payment
from .forms import ShopSettingsForm
from .models import ShoppingConfig


class ReportsView(TemplateView):
    template_name = 'shopping/reports.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        today = timezone.localdate()
        start_date = today - timedelta(days=6)

        zero = Decimal('0')

        # =====================================
        # UMUMIY HISOBOT
        # =====================================

        total_debt = Debt.objects.aggregate(
            total=Sum('amount')
        )['total'] or zero

        total_payment = Payment.objects.aggregate(
            total=Sum('amount')
        )['total'] or zero

        remaining_debt = total_debt - total_payment

        debtor_count = Debtor.objects.filter(
            isDebtor=True
        ).count()

        # =====================================
        # BUGUNGI HISOBOT
        # =====================================

        today_debt = Debt.objects.filter(
            createdAt__date=today
        ).aggregate(
            total=Sum('amount')
        )['total'] or zero

        today_payment = Payment.objects.filter(
            createdAt__date=today
        ).aggregate(
            total=Sum('amount')
        )['total'] or zero

        # =====================================
        # JORIY OY HISOBOTI
        # =====================================

        monthly_debt = Debt.objects.filter(
            createdAt__year=today.year,
            createdAt__month=today.month
        ).aggregate(
            total=Sum('amount')
        )['total'] or zero

        monthly_payment = Payment.objects.filter(
            createdAt__year=today.year,
            createdAt__month=today.month
        ).aggregate(
            total=Sum('amount')
        )['total'] or zero

        # =====================================
        # OXIRGI 7 KUNLIK HISOBOT
        # =====================================

        weekly_debts = (
            Debt.objects
            .filter(
                createdAt__date__gte=start_date,
                createdAt__date__lte=today
            )
            .annotate(day=TruncDate('createdAt'))
            .values('day')
            .annotate(total=Sum('amount'))
        )

        weekly_payments = (
            Payment.objects
            .filter(
                createdAt__date__gte=start_date,
                createdAt__date__lte=today
            )
            .annotate(day=TruncDate('createdAt'))
            .values('day')
            .annotate(total=Sum('amount'))
        )

        # Kunlar bo'yicha ma'lumotlarni lug'atga yig'ish
        debt_by_day = {
            item['day']: item['total']
            for item in weekly_debts
        }

        payment_by_day = {
            item['day']: item['total']
            for item in weekly_payments
        }

        # Oxirgi 7 kun uchun har kunlik hisobot
        weekly_reports = []

        for i in range(7):
            report_date = start_date + timedelta(days=i)

            daily_debt = debt_by_day.get(report_date, zero)
            daily_payment = payment_by_day.get(report_date, zero)

            weekly_reports.append({
                'date': report_date,
                'debt': daily_debt,
                'payment': daily_payment,
                'remaining': daily_debt - daily_payment,
            })

        # 7 kunlik jami
        weekly_debt = sum(
            (item['debt'] for item in weekly_reports),
            zero
        )

        weekly_payment = sum(
            (item['payment'] for item in weekly_reports),
            zero
        )

        weekly_remaining = weekly_debt - weekly_payment

        # =====================================
        # CONTEXT
        # =====================================

        context.update({
            # Umumiy
            'total_debt': total_debt,
            'total_payment': total_payment,
            'remaining_debt': remaining_debt,
            'debtor_count': debtor_count,

            # Bugungi
            'today_debt': today_debt,
            'today_payment': today_payment,

            # Oylik
            'monthly_debt': monthly_debt,
            'monthly_payment': monthly_payment,

            # Haftalik
            'weekly_reports': weekly_reports,
            'weekly_debt': weekly_debt,
            'weekly_payment': weekly_payment,
            'weekly_remaining': weekly_remaining,
            'start_date': start_date,
            'end_date': today,
        })

        return context


@login_required
@user_passes_test(lambda user: user.is_superuser)
def settings_view(request):
    settings = ShoppingConfig.load()

    if request.method == 'POST':
        form = ShopSettingsForm(request.POST, instance=settings)

        if form.is_valid():
            form.save()
            messages.success(request, "Sozlamalar muvaffaqiyatli saqlandi.")
            return redirect('settings')
    else:
        form = ShopSettingsForm(instance=settings)

    context = {
        'form': form,
        'settings': settings,
    }

    return render(request, 'shopping/settings.html', context)