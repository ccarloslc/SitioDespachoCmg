from django.db import models

# Create your models here.
class Personal(models.Model):
    nombre = models.CharField(db_column='Nombre', max_length=50)
    id_persona = models.IntegerField(db_column='Id_Persona', primary_key=True)
    password = models.CharField(db_column='Password', max_length=50, blank=True, null=True)
    expediente = models.IntegerField(db_column='Expediente', blank=True, null=True)
    id_grupo = models.SmallIntegerField(blank=True, null=True)
    id_eadministrativa = models.IntegerField(db_column='id_EAdministrativa', blank=True, null=True)
    numaccion = models.IntegerField(blank=True, null=True)
    id_ea_persona = models.IntegerField(db_column='id_EA_Persona', blank=True, null=True)
    activo = models.BooleanField(db_column='Activo', blank=True, null=True)
    actpass = models.BooleanField(db_column='actPass')
    id_tipopersonal = models.SmallIntegerField(db_column='id_tipoPersonal', blank=True, null=True)
    cod_subestacion = models.CharField(db_column='Cod_subestacion', max_length=7, blank=True, null=True)
    id_eadministrativa_prov = models.IntegerField(db_column='id_EAdministrativa_Prov')

    class Meta:
        managed = False
        db_table = 'Personal'
        unique_together = (('id_persona', 'id_eadministrativa_prov'),)
