from django.contrib import admin

from .models import *


# Register your models here.
admin.site.register(LoginTable)
admin.site.register(Investigatortable)
admin.site.register(courttable)
admin.site.register(Crimetable)
admin.site.register(Evidencetable)

