from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.db import models
from django.utils import timezone


class PhoneType(models.TextChoices):
    CELULAR = "celular", "Celular"
    CASA = "casa", "Casa"
    TRABAJO = "trabajo", "Trabajo"
    OTRO = "otro", "Otro"


class Contact(models.Model):
    owner: models.ForeignKey = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="contacts",
        db_column="owner_id",  # opcional, si quieres mantener el nombre de columna exacto
    )

    # Datos personales
    first_name: models.CharField = models.CharField(
        max_length=255,
        db_index=True,
    )
    last_name: models.CharField = models.CharField(
        max_length=255,
        db_index=True,
    )

    # Datos de localización
    address: models.CharField = models.CharField(max_length=255)
    municipality: models.CharField = models.CharField(
        max_length=255,
        db_index=True,
    )
    province: models.CharField = models.CharField(
        max_length=255,
        db_index=True,
    )
    ueb: models.CharField = models.CharField(
        max_length=255,
        db_index=True,
    )

    # Datos de radiocomunicación
    fm_radio_freq: models.CharField = models.CharField(
        max_length=50,
        blank=True,
    )  # Frecuencia o canal
    trunking_id: models.CharField = models.CharField(
        max_length=50,
        blank=True,
    )  # ID de Talkgroup o Radio ID

    created_at: models.DateTimeField = models.DateTimeField(
        auto_now_add=True,
    )
    updated_at: models.DateTimeField = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "contacts"

    def __str__(self):
        return self.full_name or f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()


class PhoneNumber(models.Model):
    contact: models.ForeignKey = models.ForeignKey(
        Contact,
        on_delete=models.CASCADE,
        related_name="phones",
    )
    number: models.CharField = models.CharField(
        max_length=25,
        db_index=True,
        validators=[
            RegexValidator(
                regex=r"^\+?[\d\s\-\(\)\.]+$",
                message="Introduce un número de teléfono válido.",
            )
        ],
    )
    type: models.CharField = models.CharField(
        max_length=10,
        choices=PhoneType.choices,
        default=PhoneType.CELULAR,
    )
    is_primary: models.BooleanField = models.BooleanField(
        default=False,
    )
    notes: models.TextField = models.TextField(
        blank=True,
    )  # Notas adicionales

    class Meta:
        db_table = "phone_numbers"

    def __str__(self):
        return f"{self.number} ({self.get_type_display()})"

    def save(self, *args, **kwargs):
        # Garantizar que solo haya un número primario por contacto
        if self.is_primary:
            PhoneNumber.objects.filter(contact=self.contact, is_primary=True).exclude(
                pk=self.pk
            ).update(is_primary=False)
        super().save(*args, **kwargs)
