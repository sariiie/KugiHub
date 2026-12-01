from django import forms

from core.models import (
    EmployerProfile, Job, JobApplication, PortfolioItem, Review, Skill, User, WorkerProfile,
)

_TEXT = {'class': 'text-input'}
_SEL = {'class': 'select-input'}
_AREA = {'class': 'textarea-input'}


def parse_skill_names(raw):
    """'Make-up artist, Baker' -> ['Make-up artist', 'Baker'] (no blanks/duplicates)."""
    names, seen = [], set()
    for part in (raw or '').split(','):
        name = ' '.join(part.split())
        if not name or name.lower() in seen:
            continue
        if len(name) > 50:
            raise forms.ValidationError('Each skill must be 50 characters or fewer.')
        seen.add(name.lower())
        names.append(name)
    if len(names) > 10:
        raise forms.ValidationError('Add up to 10 new skills at a time.')
    return names


class JobForm(forms.ModelForm):
    skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(), required=False,
        widget=forms.CheckboxSelectMultiple, label='Skills needed',
    )
    new_skills = forms.CharField(
        required=False, max_length=400, label="Can't find the skill? Add your own",
        widget=forms.TextInput(attrs={**_TEXT, 'placeholder': 'e.g. Dishwasher, Event Host (separate with commas)'}),
    )

    class Meta:
        model = Job
        fields = ['title', 'description', 'location', 'fee_amount', 'fee_type', 'start_date', 'skills']
        widgets = {
            'title': forms.TextInput(attrs={**_TEXT, 'maxlength': 120, 'placeholder': 'e.g. House electrical wiring repair'}),
            'description': forms.Textarea(attrs={**_AREA, 'rows': 5, 'placeholder': 'Describe the scope, tools needed, and expectations...'}),
            'location': forms.TextInput(attrs={**_TEXT, 'placeholder': 'e.g. Makati City, Metro Manila'}),
            'fee_amount': forms.NumberInput(attrs={**_TEXT, 'step': '0.01', 'min': '0', 'placeholder': '0.00'}),
            'fee_type': forms.Select(attrs=_SEL),
            'start_date': forms.DateInput(attrs={**_TEXT, 'type': 'date'}),
        }

    def clean_new_skills(self):
        return parse_skill_names(self.cleaned_data.get('new_skills', ''))


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                **_AREA,
                'rows': 3,
                'placeholder': 'Introduce yourself, mention relevant experience, or share your availability (optional)...',
            }),
        }
        labels = {'message': 'Message to employer (optional)'}


class AccountForm(forms.ModelForm):
    """Basic account details stored in USERS."""

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'phone', 'city']
        labels = {'first_name': 'First name', 'last_name': 'Last name'}
        widgets = {
            'first_name': forms.TextInput(attrs=_TEXT),
            'last_name': forms.TextInput(attrs=_TEXT),
            'phone': forms.TextInput(attrs={**_TEXT, 'placeholder': '+63 9xx xxx xxxx'}),
            'city': forms.TextInput(attrs={**_TEXT, 'placeholder': 'e.g. Quezon City'}),
        }


class WorkerProfileForm(forms.ModelForm):
    # Not a model field: WORKER_SKILLS is synced by hand in the view.
    skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(), required=False,
        widget=forms.CheckboxSelectMultiple, label='Your skills',
    )
    new_skills = forms.CharField(
        required=False, max_length=400, label='Add new skills',
        widget=forms.TextInput(attrs={**_TEXT, 'placeholder': 'e.g. Make-up artist, Hair stylist'}),
    )

    class Meta:
        model = WorkerProfile
        fields = ['headline', 'bio', 'years_experience', 'availability']
        widgets = {
            'headline': forms.TextInput(attrs={**_TEXT, 'placeholder': 'e.g. Licensed master electrician & solar technician'}),
            'bio': forms.Textarea(attrs={**_AREA, 'rows': 5, 'placeholder': 'Tell clients about your background, tools, and work ethic...'}),
            'years_experience': forms.NumberInput(attrs={**_TEXT, 'min': '0', 'max': '50'}),
            'availability': forms.Select(attrs=_SEL),
        }
        labels = {'years_experience': 'Years of experience'}

    def clean_new_skills(self):
        return parse_skill_names(self.cleaned_data.get('new_skills', ''))


class PortfolioItemForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = ['title', 'description', 'completed_on', 'photo_url']
        widgets = {
            'title': forms.TextInput(attrs={**_TEXT, 'placeholder': 'e.g. Kitchen cabinet renovation'}),
            'description': forms.Textarea(attrs={**_AREA, 'rows': 3, 'placeholder': 'Brief summary of what you built or fixed...'}),
            'completed_on': forms.DateInput(attrs={**_TEXT, 'type': 'date'}),
            'photo_url': forms.URLInput(attrs={**_TEXT, 'placeholder': 'https://... (optional)'}),
        }
        labels = {'completed_on': 'Completed on', 'photo_url': 'Photo URL (optional)'}


class EmployerProfileForm(forms.ModelForm):
    class Meta:
        model = EmployerProfile
        fields = ['employer_type', 'company_name', 'description', 'address']
        widgets = {
            'employer_type': forms.Select(attrs=_SEL),
            'company_name': forms.TextInput(attrs={**_TEXT, 'placeholder': 'Optional for individuals'}),
            'description': forms.Textarea(attrs={**_AREA, 'rows': 4, 'placeholder': 'Describe the kind of work you usually hire for...'}),
            'address': forms.TextInput(attrs={**_TEXT, 'placeholder': 'Street / Barangay / City'}),
        }
        labels = {'employer_type': 'I am a'}


class ReviewForm(forms.ModelForm):
    rating = forms.TypedChoiceField(
        choices=[(5, '5 - Excellent'), (4, '4 - Good'), (3, '3 - Okay'),
                 (2, '2 - Poor'), (1, '1 - Bad')],
        coerce=int, widget=forms.RadioSelect, label='Your rating',
    )

    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {'comment': forms.Textarea(attrs={**_AREA, 'rows': 4, 'maxlength': 500,
                                                    'placeholder': 'Share your experience...'})}
        labels = {'comment': 'Comment (optional)'}


class MessageForm(forms.Form):
    body = forms.CharField(max_length=1000, strip=True)
