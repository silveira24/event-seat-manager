from django.contrib import admin

from .models import Table, Ticket, CheckIn
# Register your models here.

admin.site.register(Table)
admin.site.register(Ticket)
admin.site.register(CheckIn)