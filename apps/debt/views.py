from django.shortcuts import redirect, render
from django.views import View, generic

from apps.debtor.models import Debtor
from .forms import DebtForm
from .models import Debt


class DebtDashboardView(View):
    template_name = 'home.html'

    def render_page(self, form):
        context = {'debts': Debt.objects.all()[:10], 'form': form}
        return render(self.request, self.template_name, context)

    def get(self, request):
        return self.render_page(DebtForm())

    def post(self, request):
        form = DebtForm(request.POST, request.FILES)

        if form.is_valid():
            data = form.cleaned_data

            if Debtor.objects.filter(fullname=data['fullname']).exists():
                form.add_error('fullname', "Qarz oluvchi allaqachon mavjud")
            else:
                debtor = Debtor.objects.create(
                    fullname=data['fullname'],
                    phone=data['phone'],
                    address=data['address'],
                    information=data['information'],
                    photo=data['photo'],
                )
                Debt.objects.create(
                    debtor=debtor,
                    amount=data['amount'],
                    description=data['description'],
                )
                return redirect(request.path)  # muvaffaqiyatli

        return self.render_page(form)  # xato bor

class DebtListView(generic.ListView):
    model = Debt
    template_name = 'debt/debt_list.html'
    context_object_name = 'debts'

    def get_queryset(self):
        return Debt.objects.filter(isActive=True)