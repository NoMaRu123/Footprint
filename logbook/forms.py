from django import forms

from .models import Entry


class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ["title", "what_i_did", "minutes_spent"]
        labels = {
            "what_i_did": "What I did and learned",
            "minutes_spent": "Minutes spent (optional)",
        }
        widgets = {"what_i_did": forms.Textarea(attrs={"rows": 4})}
