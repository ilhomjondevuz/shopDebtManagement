from django import forms

from .models import Debtor


class DebtorAddDebt(forms.Form):
    amount = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Qarz summasi',
            'step': '0.01',
            'min': '0',
        })
    )

    description = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 2,
            'placeholder': 'Qarz haqida izoh...',
        })
    )

class DebtorUpdateForm(forms.ModelForm):
    class Meta:
        model = Debtor
        fields = ['fullname', 'phone', 'address', 'information', 'photo']