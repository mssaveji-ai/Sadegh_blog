from django.contrib import messages
from django.shortcuts import render
from django.views.generic.edit import CreateView
from .form import ContactUsForm
from django.urls import reverse_lazy

class ContactUsView(CreateView):
    template_name = 'contact/contact_us.html'
    form_class = ContactUsForm
    success_url = reverse_lazy('contact-us')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Your message has been sent successfully!')
        return response
    


