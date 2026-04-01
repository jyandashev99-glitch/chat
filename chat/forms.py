from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class RegistrationForm(forms.ModelForm):
    phone_number = forms.CharField(max_length=15, label="Telefon raqam", widget=forms.TextInput(attrs={'placeholder': '+998901234567'}))
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput(), label="Parol")
    password_confirm = forms.CharField(widget=forms.PasswordInput(), label="Parolni tasdiqlang")

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("Bu username band. Boshqasini tanlang.")
        return username

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password != password_confirm:
            raise ValidationError("Parollar bir-biriga mos kelmadi!")
        return cleaned_data