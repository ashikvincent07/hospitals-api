from django.db import models

class Hospital(models.Model):

    name = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    department = models.CharField(max_length=200)

    doctor_incharge = models.CharField(max_length=200)

    total_beds = models.PositiveIntegerField()

    available_beds = models.PositiveIntegerField()
    
    contact_number = models.CharField(max_length=20)
    
    is_emergency = models.BooleanField()
