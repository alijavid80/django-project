from django import forms

# from .models import User


class UserRegisterForm(forms.Form):

    username = forms.CharField()
    first_name = forms.CharField(required=False)
    last_name = forms.CharField(required=False)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput(render_value=False))
    # class Meta:
    #     model = User
    #     fields = ('username', 'first_name', 'last_name', 'email', 'password')
    #     widgets = {
    #         'password': forms.PasswordInput(render_value=False)
    #     }



class UserLoginForm(forms.Form):

    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput(render_value=False))
    # class Meta:
    #     model = User
    #     fields = ('username', 'password')
    #     widgets = {
    #         'password': forms.PasswordInput(render_value=False)
    #     }


class CheckForm(forms.Form):
    check_box = forms.BooleanField()