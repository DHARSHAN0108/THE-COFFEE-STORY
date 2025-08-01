from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['name', 'email', 'message', 'rating']  # Make sure these match your model fields
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
            'rating': forms.Select(choices=[(1, '1 Star'), (2, '2 Stars'), 
                                          (3, '3 Stars'), (4, '4 Stars'), 
                                          (5, '5 Stars')])
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update({'placeholder': 'Your name'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Your email'})
        self.fields['message'].widget.attrs.update({'placeholder': 'Your review message'})