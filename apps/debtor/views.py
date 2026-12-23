from django.views.generic import ListView

from .models import Debtor


class DebtorListView(ListView):
    model = Debtor
    template_name = 'debtor/debtor_list.html'
    context_object_name = 'debtor_list'

    def get_queryset(self):
        return Debtor.objects.filter(isDebtor=True)