from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import User

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label= "User",
        widget=forms.TextInput(attrs={'class':'form-control'})

    )
    password = forms.CharField(
        label= "Password",
        widget=forms.PasswordInput(attrs={'class':'form-control'})
    )
class RegisterForm(UserCreationForm):
    rol = forms.ChoiceField(choices=[
             ('admin','Administrator'),
             ('pharmacist','Pharmacist'),
             ('cashier','Cashier')],widget=forms.Select(attrs={'class':'form-control'}))
    class Meta:
        model = User
        fields = ('username','email','rol','password1','password2')
        widgets = {
            'username': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),


        }
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este email ya fue registrado")
        return email