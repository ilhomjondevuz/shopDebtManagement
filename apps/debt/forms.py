from django import forms


class DebtForm(forms.Form):
    fullname = forms.CharField(label="F.I.Sh.", max_length=150)
    phone = forms.CharField(label="Telefon raqami", max_length=20, required=False)
    address = forms.CharField(label="Manzil", max_length=150, required=False)
    information = forms.CharField(label="Qarzdor haqida", widget=forms.Textarea, required=False)
    photo = forms.ImageField(label="Rasm", required=False)
    amount = forms.DecimalField(label="Qarz summasi (so'm)", max_digits=12, decimal_places=2, min_value=0.01)
    description = forms.CharField(label="Izoh", widget=forms.Textarea, required=False)