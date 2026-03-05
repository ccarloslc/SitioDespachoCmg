from django.db import models


class Aperturasdnc(models.Model):
    id_provincia = models.CharField(db_column='Id_Provincia', primary_key=True,
                                    max_length=3)  # Field name made lowercase.
    ano = models.SmallIntegerField()
    mes = models.SmallIntegerField()
    cant_distribucion = models.IntegerField(db_column='Cant_Distribucion', blank=True,
                                            null=True)  # Field name made lowercase.
    eds_distribucion = models.FloatField(db_column='Eds_Distribucion', blank=True,
                                         null=True)  # Field name made lowercase.
    cant_subtransmision = models.IntegerField(db_column='Cant_Subtransmision', blank=True,
                                              null=True)  # Field name made lowercase.
    eds_subtransmision = models.FloatField(db_column='Eds_Subtransmision', blank=True,
                                           null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'AperturasDNC'
        unique_together = (('id_provincia', 'ano', 'mes'),)


class BcNulec(models.Model):
    id_provincia = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    cant_bc_ins = models.IntegerField(blank=True, null=True)
    ckvar_ins = models.IntegerField(blank=True, null=True)
    ckvar_enserv = models.IntegerField(blank=True, null=True)
    cant_bc_fs = models.IntegerField(blank=True, null=True)
    cant_nulec_ins = models.IntegerField(blank=True, null=True)
    cant_nulec_enserv = models.IntegerField(blank=True, null=True)
    nulec_enserv_tb = models.IntegerField(blank=True, null=True)
    observ = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Bc_Nulec'
        unique_together = (('id_provincia', 'fecha'),)


class Combustiblednc(models.Model):
    id_provincia = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    comb_diesel = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    gen_diesel = models.DecimalField(max_digits=8, decimal_places=3, blank=True, null=True)
    comb_fuel = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    gen_fuel = models.DecimalField(max_digits=8, decimal_places=3, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'CombustibleDNC'
        unique_together = (('id_provincia', 'fecha'),)


class Interrupcionesdnc(models.Model):
    id = models.IntegerField(db_column='ID', auto_created=True)  # Field name made lowercase.
    id_provincia = models.CharField(db_column='Id_Provincia', primary_key=True,
                                    max_length=3)  # Field name made lowercase.
    fecha = models.DateTimeField(db_column='Fecha')  # Field name made lowercase.
    subtransmision = models.IntegerField(db_column='Subtransmision', blank=True,
                                         null=True)  # Field name made lowercase.
    primario = models.IntegerField(db_column='Primario', blank=True, null=True)  # Field name made lowercase.
    secundario = models.IntegerField(db_column='Secundario', blank=True, null=True)  # Field name made lowercase.
    servicio = models.IntegerField(db_column='Servicio', blank=True, null=True)  # Field name made lowercase.
    causa = models.CharField(db_column='Causa', max_length=250, blank=True, null=True)  # Field name made lowercase.
    afectados = models.IntegerField(blank=True, null=True)
    tprom = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    transmision = models.IntegerField(blank=True, null=True)
    pronos_soluc = models.CharField(max_length=250, blank=True, null=True)
    tmax = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    causamax = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'InterrupcionesDNC'
        unique_together = (('id_provincia', 'fecha'),)


class MspeerLsns(models.Model):
    last_updated = models.DateTimeField(blank=True, null=True)
    originator = models.CharField(max_length=128)
    originator_db = models.CharField(max_length=128)
    originator_publication = models.CharField(max_length=128)
    originator_publication_id = models.IntegerField(blank=True, null=True)
    originator_db_version = models.IntegerField(blank=True, null=True)
    originator_lsn = models.BinaryField(blank=True, null=True)
    originator_version = models.IntegerField(blank=True, null=True)
    originator_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'MSpeer_lsns'
        unique_together = (
            ('originator', 'originator_db', 'originator_publication_id', 'originator_db_version', 'originator_lsn'),)


class MspeerOriginatoridHistory(models.Model):
    originator_publication = models.CharField(max_length=128)
    originator_id = models.IntegerField()
    originator_node = models.CharField(max_length=128)
    originator_db = models.CharField(max_length=128)
    originator_db_version = models.IntegerField()
    originator_version = models.IntegerField()
    inserted_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'MSpeer_originatorid_history'
        unique_together = (
            ('originator_publication', 'originator_id', 'originator_node', 'originator_db', 'originator_db_version'),)


class MedFrontera(models.Model):
    id_provincia = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    cant_med = models.IntegerField(blank=True, null=True)
    cant_serv = models.IntegerField(blank=True, null=True)
    obs = models.CharField(max_length=1000, blank=True, null=True)
    entrada = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    salida = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Med_Frontera'
        unique_together = (('id_provincia', 'fecha'),)


class TiuDnc(models.Model):
    id_provincia = models.CharField(primary_key=True, max_length=3)
    ano = models.SmallIntegerField()
    mes = models.SmallIntegerField()
    tiu_secundario = models.DecimalField(max_digits=6, decimal_places=3, blank=True, null=True)
    tiu_servicio = models.DecimalField(max_digits=6, decimal_places=3, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'TIU_DNC'
        unique_together = (('id_provincia', 'ano', 'mes'),)


class Datdembar(models.Model):
    idprov = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    dem1 = models.SmallIntegerField(blank=True, null=True)
    dem2 = models.SmallIntegerField(blank=True, null=True)
    dem3 = models.SmallIntegerField(blank=True, null=True)
    dem4 = models.SmallIntegerField(blank=True, null=True)
    dem5 = models.SmallIntegerField(blank=True, null=True)
    dem6 = models.SmallIntegerField(blank=True, null=True)
    dem7 = models.SmallIntegerField(blank=True, null=True)
    dem8 = models.SmallIntegerField(blank=True, null=True)
    dem9 = models.SmallIntegerField(blank=True, null=True)
    dem10 = models.SmallIntegerField(blank=True, null=True)
    dem11 = models.SmallIntegerField(blank=True, null=True)
    dem12 = models.SmallIntegerField(blank=True, null=True)
    dem13 = models.SmallIntegerField(blank=True, null=True)
    dem14 = models.SmallIntegerField(blank=True, null=True)
    dem15 = models.SmallIntegerField(blank=True, null=True)
    dem16 = models.SmallIntegerField(blank=True, null=True)
    dem17 = models.SmallIntegerField(blank=True, null=True)
    dem18 = models.SmallIntegerField(blank=True, null=True)
    dem19 = models.SmallIntegerField(blank=True, null=True)
    dem20 = models.SmallIntegerField(blank=True, null=True)
    dem21 = models.SmallIntegerField(blank=True, null=True)
    dem22 = models.SmallIntegerField(blank=True, null=True)
    dem23 = models.SmallIntegerField(blank=True, null=True)
    dem24 = models.SmallIntegerField(blank=True, null=True)
    dem25 = models.SmallIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datdembar'
        unique_together = (('idprov', 'fecha'),)


class Datdembarsa(models.Model):
    idsa = models.CharField(primary_key=True, max_length=5)
    fecha = models.DateTimeField()
    dem1 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem2 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem3 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem4 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem5 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem6 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem7 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem8 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem9 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem10 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem11 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem12 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem13 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem14 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem15 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem16 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem17 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem18 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem19 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem20 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem21 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem22 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem23 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem24 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    dem25 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datdembarsa'
        unique_together = (('idsa', 'fecha'),)


class Datenerdia(models.Model):
    idprov = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    genindca = models.DecimalField(max_digits=6, decimal_places=1, blank=True, null=True)
    entindca = models.DecimalField(max_digits=6, decimal_places=1, blank=True, null=True)
    cbb1 = models.SmallIntegerField(blank=True, null=True)
    cbb2 = models.SmallIntegerField(blank=True, null=True)
    cbb3 = models.SmallIntegerField(blank=True, null=True)
    eds = models.SmallIntegerField(blank=True, null=True)
    edsdef = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    edstra = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    edsdis = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datenerdia'
        unique_together = (('idprov', 'fecha'),)


class Datenerdiasa(models.Model):
    idsa = models.CharField(primary_key=True, max_length=5)
    fecha = models.DateTimeField()
    cbb1 = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    cbb2 = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    cbb3 = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    eds = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datenerdiasa'
        unique_together = (('idsa', 'fecha'),)


class Datmicrosa(models.Model):
    idsa = models.CharField(max_length=5)
    fecha = models.DateTimeField(primary_key=True)
    cons_fuel = models.DecimalField(max_digits=8, decimal_places=3, blank=True, null=True)
    cons_diesel = models.DecimalField(max_digits=8, decimal_places=3, blank=True, null=True)
    genbru_d = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    insumo_d = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    genbru_f = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    insumo_f = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    genbru_e = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    insumo_e = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    genbru_s = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    insumo_s = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    metro_d = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    metro_f = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    hora_max = models.CharField(max_length=5, blank=True, null=True)
    max_dem = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datmicrosa'
        ordering = ['-fecha']
        unique_together = (('idsa', 'fecha'),)


class Datprbar(models.Model):
    idprov = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    pr1 = models.SmallIntegerField(blank=True, null=True)
    pr2 = models.SmallIntegerField(blank=True, null=True)
    pr3 = models.SmallIntegerField(blank=True, null=True)
    pr4 = models.SmallIntegerField(blank=True, null=True)
    pr5 = models.SmallIntegerField(blank=True, null=True)
    pr6 = models.SmallIntegerField(blank=True, null=True)
    pr7 = models.SmallIntegerField(blank=True, null=True)
    pr8 = models.SmallIntegerField(blank=True, null=True)
    pr9 = models.SmallIntegerField(blank=True, null=True)
    pr10 = models.SmallIntegerField(blank=True, null=True)
    pr11 = models.SmallIntegerField(blank=True, null=True)
    pr12 = models.SmallIntegerField(blank=True, null=True)
    pr13 = models.SmallIntegerField(blank=True, null=True)
    pr14 = models.SmallIntegerField(blank=True, null=True)
    pr15 = models.SmallIntegerField(blank=True, null=True)
    pr16 = models.SmallIntegerField(blank=True, null=True)
    pr17 = models.SmallIntegerField(blank=True, null=True)
    pr18 = models.SmallIntegerField(blank=True, null=True)
    pr19 = models.SmallIntegerField(blank=True, null=True)
    pr20 = models.SmallIntegerField(blank=True, null=True)
    pr21 = models.SmallIntegerField(blank=True, null=True)
    pr22 = models.SmallIntegerField(blank=True, null=True)
    pr23 = models.SmallIntegerField(blank=True, null=True)
    pr24 = models.SmallIntegerField(blank=True, null=True)
    pr25 = models.SmallIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datprbar'
        unique_together = (('idprov', 'fecha'),)


class Datprbarsa(models.Model):
    idsa = models.CharField(primary_key=True, max_length=5)
    fecha = models.DateTimeField()
    pr1 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr2 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr3 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr4 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr5 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr6 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr7 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr8 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr9 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr10 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr11 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr12 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr13 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr14 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr15 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr16 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr17 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr18 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr19 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr20 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr21 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr22 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr23 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr24 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    pr25 = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datprbarsa'
        unique_together = (('idsa', 'fecha'),)


class Dtproperties(models.Model):
    objectid = models.IntegerField(blank=True, null=True)
    property = models.CharField(max_length=64)
    value = models.CharField(max_length=255, blank=True, null=True)
    uvalue = models.CharField(max_length=255, blank=True, null=True)
    lvalue = models.BinaryField(blank=True, null=True)
    version = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'dtproperties'
        unique_together = (('id', 'property'),)


class Equiposfs(models.Model):
    num = models.BigAutoField(primary_key=True)
    idprov = models.CharField(max_length=3)
    fecha = models.DateTimeField()
    empresa = models.CharField(max_length=50)
    sub_cto = models.CharField(max_length=50)
    equipo = models.CharField(max_length=50)
    tfs = models.IntegerField()
    fechaplan = models.DateTimeField(blank=True, null=True)
    causa = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'equiposfs'
        unique_together = (('num', 'idprov'),)


class MsaDaf(models.Model):
    idprov = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    interruptor = models.CharField(max_length=15)
    causa = models.CharField(max_length=2, blank=True, null=True)
    evento = models.CharField(max_length=500, blank=True, null=True)
    frecmin = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    frecajus = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    df_dt = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    df_dt_ajus = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    tiempo_df_dt = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    tiempo_df_dt_ajus = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    tiempo = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    tiempoajus = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    operacion = models.CharField(max_length=2, blank=True, null=True)
    mw = models.DecimalField(db_column='MW', max_digits=7, decimal_places=3, blank=True,
                             null=True)  # Field name made lowercase.
    eds = models.DecimalField(db_column='EDS', max_digits=7, decimal_places=3, blank=True,
                              null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'msa_daf'
        unique_together = (('idprov', 'fecha', 'interruptor'),)


class PanelesfsSa(models.Model):
    idprov = models.CharField(primary_key=True, max_length=3)
    fecha = models.DateTimeField()
    b30 = models.IntegerField(db_column='B30', blank=True, null=True)  # Field name made lowercase.
    b60 = models.IntegerField(db_column='B60', blank=True, null=True)  # Field name made lowercase.
    b90 = models.IntegerField(db_column='B90', blank=True, null=True)  # Field name made lowercase.
    b180 = models.IntegerField(db_column='B180', blank=True, null=True)  # Field name made lowercase.
    b1a = models.IntegerField(db_column='B1A', blank=True, null=True)  # Field name made lowercase.
    bm1a = models.IntegerField(db_column='BM1A', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'panelesfs_sa'
        unique_together = (('idprov', 'fecha'),)
