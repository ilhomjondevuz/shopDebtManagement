from django import forms

from .models import ShoppingConfig


class ShopSettingsForm(forms.ModelForm):
    class Meta:
        model = ShoppingConfig
        fields = [
            'name',
            'owner_name',
            'phone',
            'address',
            'footer_note',
            'show_decimal',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Do'kon nomini kiriting",
            }),
            'owner_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Mas'ul shaxs F.I.SH",
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+998 90 123 45 67',
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Do‘kon manzilini kiriting',
            }),
            'footer_note': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Qo'shimcha izoh",
            }),
            'show_decimal': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }