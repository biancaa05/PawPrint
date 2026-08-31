from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from pets.models import Pet, Trait, UserProfile

class PawPalRegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True, label="Prenume")
    last_name = forms.CharField(max_length=30, required=True, label="Nume de familie")
    email = forms.EmailField(max_length=254, required=True, label="Adresa de email")

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput(attrs={'multiple': True}))
        super().__init__(*args, **kwargs)
    
    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result
    
class PetForm(forms.ModelForm):
    photos = MultipleFileField(
        label="📸 Încarcă una sau mai multe poze (ține apăsat Ctrl pentru a selecta mai multe)", 
        required=False
    )
    class Meta:
        model = Pet
        fields = ('species', 'breed', 'age_years', 'age_months', 'traits', 'description')
        
        labels = {
            'species': 'Din ce specie face parte?',
            'breed': 'Care este rasa?',
            'age_years': 'Vârsta (ani)',
            'age_months': 'Luni (opțional)',
            'traits': 'Trăsături de caracter (ține apăsat Ctrl ca să selectezi mai multe)',
            'description': 'Spune-ne povestea lui/ei',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['profile_picture', 'preferences']
        
        labels = {
            'profile_picture': '📸 Poza ta de profil',
            'preferences': 'Ce trăsături cauți la viitorul tău prieten?',
        }