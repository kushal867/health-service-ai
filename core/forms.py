from django import forms
from .models import SicknessQuery

class SicknessQueryForm(forms.ModelForm):
    class Meta:
        model = SicknessQuery
        fields = ['symptoms']
        widgets = {
            'symptoms': forms.Textarea(attrs={'rows':3, 'placeholder':'Enter your symptoms here...'})
        }

    def clean_symptoms(self):
        symptoms = self.cleaned_data.get('symptoms', '')
        if symptoms:
            symptoms = symptoms.strip()
        if not symptoms:
            raise forms.ValidationError('Please describe your symptoms.')
        if len(symptoms) < 10:
            raise forms.ValidationError('Please provide a bit more detail (at least 10 characters).')
        return symptoms