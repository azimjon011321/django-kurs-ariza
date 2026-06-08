
from django import forms


class ContactForm(forms.Form):
    YONALISH = [
        ("back", "backend"),
        ("front", "frontend"),
        ("mobile", "mobil dasturlash"),
    ]

    full_name = forms.CharField(max_length=100, label="To'liq ism")
    phone_no = forms.CharField(max_length=20, label="Telefon raqam")
    age = forms.IntegerField(label="Yosh")
    direction = forms.ChoiceField(choices=YONALISH, label="Yo'nalish")
    have_experiment = forms.BooleanField(required=False, label="Dasturlash tajribangiz bormi")
    addition = forms.CharField(widget=forms.Textarea(), label="Qo'shimcha ma'lumot", required=False)


