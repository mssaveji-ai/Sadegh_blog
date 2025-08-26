from tkinter import Widget
from django import forms
from .models import ContactUsModel

class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactUsModel
        fields = ['fullname','email','subject','text']
        Widget = {'fullname': forms.TextInput(attrs={'class':'form-control'}),
                  'email': forms.TextInput(attrs={'class':'form-control'}),
                  'subject': forms.TextInput(attrs={'class':'form-control'}),
                  'text': forms.TextInput(attrs={'class':'form-control'})
                                                                                                                                  }
