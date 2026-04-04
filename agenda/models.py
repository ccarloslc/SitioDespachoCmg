from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models


class PhoneType(models.TextChoices):
    CELULAR = "celular", "Celular"
    CASA = "casa", "Casa"
    TRABAJO = "trabajo", "Trabajo"
    OTRO = "otro", "Otro"


class Contact(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="contacts",
    )

    first_name = models.CharField(max_length=255, db_index=True)
    last_name = models.CharField(max_length=255, db_index=True)
    email = models.EmailField(max_length=255, blank=True, default="")

    address = models.CharField(max_length=255, blank=True, default="")
    municipality = models.CharField(
        max_length=255, db_index=True, blank=True, default=""
    )
    province = models.CharField(max_length=255, db_index=True, blank=True, default="")
    ueb = models.CharField(max_length=255, db_index=True, blank=True, default="")

    fm_radio_freq = models.CharField(max_length=50, blank=True, default="")
    trunking_id = models.CharField(
        max_length=50,
        blank=True,
        default="",
    )

    is_public = models.BooleanField(
        default=False,
        help_text="Si está marcado, el contacto será visible para todos los usuarios.",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "contacts"
        ordering = ["last_name", "first_name"]
        indexes = [  # noqa: RUF012
            models.Index(fields=["last_name", "first_name"]),
            models.Index(fields=["municipality", "province"]),
            models.Index(fields=["is_public"]),
        ]

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def is_public_badge(self):
        if self.is_public:
            return '<span class="badge bg-success">Público</span>'
        return '<span class="badge bg-secondary">Privado</span>'

    is_public_badge.short_description = "Visibilidad"
    is_public_badge.allow_tags = True

    def clean(self):
        super().clean()
        if self.is_public:
            duplicates = Contact.objects.filter(
                is_public=True,
                first_name__iexact=self.first_name,
                last_name__iexact=self.last_name,
            )
            if self.pk:
                duplicates = duplicates.exclude(pk=self.pk)
            if duplicates.exists():
                raise ValidationError(
                    f"Ya existe un contacto público con el nombre "
                    f"'{self.first_name} {self.last_name}'. "
                    f"No se permiten duplicados en contactos públicos."
                )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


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
            ),
        ],
    )
    type: models.CharField = models.CharField(
        max_length=10,
        choices=PhoneType.choices,
        default=PhoneType.CELULAR,
    )
    is_primary: models.BooleanField = models.BooleanField(default=False)
    notes: models.TextField = models.TextField(blank=True, default="")

    class Meta:
        db_table = "phone_numbers"
        ordering = ["-is_primary", "type"]  # noqa: RUF012

    def __str__(self):
        return f"{self.number} ({self.get_type_display()})"

    def save(self, *args, **kwargs):
        if self.is_primary:
            PhoneNumber.objects.filter(contact=self.contact, is_primary=True).exclude(
                pk=self.pk,
            ).update(is_primary=False)
        super().save(*args, **kwargs)
