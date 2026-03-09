from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class PhoneType(models.TextChoices):
    CELULAR = "celular", "Celular"
    CASA = "casa", "Casa"
    TRABAJO = "trabajo", "Trabajo"
    OTRO = "otro", "Otro"


# class User(models.Model):
#     username: models.CharField = models.CharField(
#         max_length=150,
#         unique=True,
#         db_index=True,
#     )  # ok
#     email: models.EmailField = models.EmailField(
#         unique=True,
#         db_index=True,
#     )
#     hashed_password: models.CharField = models.CharField(
#         max_length=128,
#     )  # Django normalmente usa password hasheada
#     is_active: models.BooleanField = models.BooleanField(
#         default=True,
#     )
#     created_at: models.DateTimeField = models.DateTimeField(
#         default=timezone.now,
#     )

#     class Meta:
#         db_table = "users"  # opcional, para mantener el nombre de tabla

#     def __str__(self):
#         return self.username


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
    full_name: models.CharField = models.CharField(
        max_length=255,
    )  # Podrías llenarlo automáticamente en save()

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

    def save(self, *args, **kwargs):
        # Opcional: generar full_name automáticamente si está vacío
        if not self.full_name:
            self.full_name = f"{self.first_name} {self.last_name}".strip()
        super().save(*args, **kwargs)


class PhoneNumber(models.Model):
    contact: models.ForeignKey = models.ForeignKey(
        Contact,
        on_delete=models.CASCADE,
        related_name="phones",
    )
    number: models.CharField = models.CharField(
        max_length=20,
        db_index=True,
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
