from django.db import models
from rest_framework.fields import CharField


# Create your models here.

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Doctor(models.Model):
    full_name = models.CharField(max_length=150)
    speciality = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="doctors",)
    phone = CharField(max_length=20)
    experience_years = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.full_name

class Patient(models.Model):
    full_name = models.CharField(max_length=150)
    birth_date = models.DateField()
    phone = CharField(max_length=20)
    address = models.CharField(blank=True, max_length=255)

    def __str__(self):
        return self.full_name

class Appointment(models.Model):
    STATUS_CHOICES = [('pending', 'Kutilmoqda'), ('completed', 'Yakunlangan'), ('cancelled', 'Bekor qilingan')]

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="appointments",
    )
    patient = models.ForeignKey(
        Patient,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="appointments",
    )
    appointment_date = models.DateTimeField()
    reason = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    def __str__(self):
        doctor_name = self.doctor.full_name if self.doctor else "Biriktirilmagan"
        patient_name = self.patient.full_name if self.patient else "Noma'lum bemor"
        return f"{patient_name} -> {doctor_name}"