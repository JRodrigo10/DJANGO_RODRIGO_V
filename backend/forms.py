from django import forms
from django.contrib.auth import get_user_model

from .models import persona

User = get_user_model()


class PersonaForm(forms.ModelForm):
    """Crea o edita persona y su usuario desde el dashboard (solo backend)."""

    username = forms.CharField(
        label='Nombre de usuario',
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control rounded-0'}),
    )
    first_name = forms.CharField(
        label='Nombres',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control rounded-0'}),
    )
    last_name = forms.CharField(
        label='Apellidos',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control rounded-0'}),
    )
    password = forms.CharField(
        label='Contraseña',
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control rounded-0'}),
        help_text='Obligatoria al crear. En edición, déjela vacía para no cambiarla.',
    )

    class Meta:
        model = persona
        fields = ['dni', 'telefono', 'direccion']
        widgets = {
            'dni': forms.TextInput(attrs={'class': 'form-control rounded-0'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control rounded-0'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control rounded-0'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance._state.adding and self.instance.usuario_id:
            user = self.instance.usuario
            self.fields['username'].initial = user.username
            self.fields['first_name'].initial = user.first_name
            self.fields['last_name'].initial = user.last_name
            self.fields['password'].required = False
        else:
            self.fields['password'].required = True

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if not username:
            raise forms.ValidationError('Ingresa un nombre de usuario.')
        qs = User.objects.filter(username=username)
        if not self.instance._state.adding and self.instance.usuario_id:
            qs = qs.exclude(pk=self.instance.usuario_id)
        if qs.exists():
            raise forms.ValidationError('Ese nombre de usuario ya existe.')
        return username

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if self.instance._state.adding and not password:
            raise forms.ValidationError('La contraseña es obligatoria al crear una persona.')
        return password

    def save(self, commit=True):
        persona_obj = super().save(commit=False)
        username = self.cleaned_data['username']
        password = self.cleaned_data.get('password')

        if not self.instance._state.adding and persona_obj.usuario_id:
            user = persona_obj.usuario
            user.username = username
            user.first_name = self.cleaned_data.get('first_name', '')
            user.last_name = self.cleaned_data.get('last_name', '')
            if password:
                user.set_password(password)
            user.save()
        else:
            user = User.objects.create_user(
                username=username,
                password=password,
                first_name=self.cleaned_data.get('first_name', ''),
                last_name=self.cleaned_data.get('last_name', ''),
            )
            persona_obj.usuario = user

        if commit:
            persona_obj.save()
        return persona_obj
