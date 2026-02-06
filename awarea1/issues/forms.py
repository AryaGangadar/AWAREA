from django import forms
from .models import Issue, Authority
from .models import Feedback


class IssueForm(forms.ModelForm):
    authority = forms.ModelChoiceField(
        queryset=Authority.objects.filter(is_active=True),
        empty_label="Select Responsible Authority"
    )

    class Meta:
        model = Issue
        fields = ['title', 'description', 'location', 'authority']
from .models import Feedback
class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ["category", "subject", "message"]
