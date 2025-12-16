from django.forms import ModelForm

from evidenceapp.models import *


class CourtForm(ModelForm):
    class Meta:
        model=courttable
        fields='__all__'