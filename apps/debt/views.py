from django.views import generic

from .models import Debt


class DebtListView(generic.ListView):
    template_name = 'debt/debtList.html'
    context_object_name = 'debts'
    queryset = Debt.objects.all()