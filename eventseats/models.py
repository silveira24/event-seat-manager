from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

# Create your models here.

class Table(models.Model):
    number = models.IntegerField(unique=True)
    capacity = models.IntegerField(default=4)
    isPaid = models.BooleanField(default=False)
    owner = models.CharField(max_length=50)
    sold_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tables_sold")

    def __str__(self):
        return f"Mesa {self.number} ({self.owner})"

    class Meta:
        ordering = ['number']

class Ticket(models.Model):
    table = models.ForeignKey(Table, on_delete=models.SET_NULL, null=True, blank=True, related_name="tickets")
    owner = models.CharField(max_length=50, null=True, blank=True)
    sold_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tickets_sold")
    sold_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.table and self.owner:
            return f"senha: {self.owner} - {self.table}"
        if self.table:
            return f"senha da Mesa {self.table.number}"
        return f"Senha avulsa: {self.owner or "Sem nome"}"

class CheckIn(models.Model):
    ticket = models.OneToOneField(Ticket, on_delete=models.CASCADE, related_name="checkin")
    checkin_time = models.DateTimeField(auto_now_add=True)
    validated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="checkins")

    def __str__(self):
        return f"Check-in de {self.ticket} às {self.checkin_time}"

@receiver(post_save, sender=Table)
def create_table_tickets(sender, instance, created, **kwargs):
    if created:
        for i in range(instance.capacity):
            Ticket.objects.create(
                table=instance, 
                sold_by=instance.sold_by
            )