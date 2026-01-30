from django import forms
from django.contrib.auth.models import User
from .models import Category, Language, AudioFile

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Mot de passe', required=True)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label='Confirmer le mot de passe', required=True)
    role = forms.ChoiceField(choices=[('user', 'Journalist'), ('staff', 'Archivist'), ('admin', 'Administrator')], label='Rôle de l\'utilisateur')
    is_active = forms.BooleanField(required=False, initial=True, label='Compte actif')

    class Meta:
        model = User
        fields = ['username', 'email', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ajouter les attributs CSS Bootstrap aux champs
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput) or isinstance(field.widget, forms.EmailInput):
                field.widget.attrs.update({'class': 'form-control'})
        self.fields['password'].widget.attrs.update({'class': 'form-control'})
        self.fields['password_confirm'].widget.attrs.update({'class': 'form-control'})
        self.fields['role'].widget.attrs.update({'class': 'form-select'})

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm:
            if password != password_confirm:
                raise forms.ValidationError("Les mots de passe ne correspondent pas.")
        
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            user.set_password(password)
        
        # Configurer les rôles en fonction du choix
        role = self.cleaned_data.get('role')
        if role == 'admin':
            user.is_staff = True
            user.is_superuser = True
        elif role == 'staff':
            user.is_staff = True
            user.is_superuser = False
        else:  # user
            user.is_staff = False
            user.is_superuser = False
        
        if commit:
            user.save()
        return user

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']

class AudioFileForm(forms.ModelForm):
    class Meta:
        model = AudioFile
        fields = ['category', 'language', 'band_number', 'recording_number', 'title', 'subtitle', 'producer', 'recording_date', 'duration', 'speed', 'broadcast_date', 'file', 'description']
        widgets = {
            'recording_date': forms.DateInput(attrs={'type': 'date'}),
            'broadcast_date': forms.DateInput(attrs={'type': 'date'}),
            'duration': forms.TimeInput(attrs={'type': 'time'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Rendre les champs optionnels
        self.fields['producer'].required = False
        self.fields['speed'].required = False
        self.fields['recording_number'].required = False
        self.fields['band_number'].required = False
