from django.db import models


class Subestaciones(models.Model):
    nombre = models.CharField(max_length=64)
    id_ion = models.IntegerField(unique=True, db_column='id_ION', null=True, blank=True)

    class Meta:
        ordering = ['-nombre']

    def __str__(self):
        return self.nombre


class DescQuantityId(models.Model):
    subestacion = models.ForeignKey("Subestaciones", related_name="sub_desc", on_delete=models.CASCADE)
    codigo = models.CharField(max_length=32, null=True, blank=True)
    source_id = models.IntegerField(null=True, blank=True)
    ia = models.IntegerField(null=True, blank=True)
    ib = models.IntegerField(null=True, blank=True)
    ic = models.IntegerField(null=True, blank=True)
    vab = models.IntegerField(null=True, blank=True)
    vbc = models.IntegerField(null=True, blank=True)
    vca = models.IntegerField(null=True, blank=True)
    van = models.IntegerField(null=True, blank=True)
    vbn = models.IntegerField(null=True, blank=True)
    vcn = models.IntegerField(null=True, blank=True)
    p = models.IntegerField(null=True, blank=True)
    q = models.IntegerField(null=True, blank=True)
    s = models.IntegerField(null=True, blank=True)
    metro_ent = models.IntegerField(null=True, blank=True)
    metro_sal = models.IntegerField(null=True, blank=True)
    coseno = models.IntegerField(null=True, blank=True)
    ine = models.IntegerField(null=True, blank=True)
    source_idv = models.IntegerField(null=True, blank=True)
    es_totalizador = models.BooleanField(default=False)

    def __str__(self):
        return self.codigo
