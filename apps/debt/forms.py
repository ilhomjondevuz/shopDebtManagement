from django import forms


class DebtForm(forms.Form):
    fullname = forms.CharField(max_length=150, required=True)
    phone = forms.CharField(max_length=20, required=False)
    address = forms.CharField(max_length=150, required=False)
    information = forms.CharField(widget=forms.Textarea, required=False)
    photo = forms.ImageField(required=False)
    amount = forms.DecimalField(max_digits=12, decimal_places=2)
    description = forms.CharField(widget=forms.Textarea, required=False)