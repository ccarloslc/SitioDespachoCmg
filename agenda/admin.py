from django.contrib import admin

from agenda.models import Contact, PhoneNumber


class PhoneNumberInline(admin.TabularInline):
    model = PhoneNumber
    extra = 1
    fields = ("number", "type", "is_primary", "notes")


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "is_public_badge",
        "email",
        "municipality",
        "province",
        "owner",
        "created_at",
    )
    list_filter = ("is_public", "province", "municipality", "ueb", "created_at")
    search_fields = ("first_name", "last_name", "email", "address")
    readonly_fields = ("created_at", "updated_at")
    list_select_related = ("owner",)
    date_hierarchy = "created_at"
    ordering = ("last_name", "first_name")
    inlines = [PhoneNumberInline]
    fieldsets = (
        (
            "Información personal",
            {"fields": ("owner", "first_name", "last_name", "email")},
        ),
        ("Ubicación", {"fields": ("address", "municipality", "province", "ueb")}),
        ("Radiocomunicación", {"fields": ("fm_radio_freq", "trunking_id")}),
        ("Fechas", {"fields": ("created_at", "updated_at"), "classes": ("collapse",)}),
    )


@admin.register(PhoneNumber)
class PhoneNumberAdmin(admin.ModelAdmin):
    list_display = ("number", "type", "contact", "is_primary")
    list_filter = ("type", "is_primary")
    search_fields = ("number", "contact__first_name", "contact__last_name")
    list_select_related = ("contact",)
    ordering = ("contact__last_name", "contact__first_name")
