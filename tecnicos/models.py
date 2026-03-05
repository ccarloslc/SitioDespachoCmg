from django.db import models
from django.contrib.auth.models import User
from django.db.models import Q


# Create your models here.

class DiarioQuery(models.QuerySet):
    def todos(self):
        return self.all()


class DiarioManager(models.Manager):
    def get_queryset(self):
        queryset = DiarioQuery(self.model, using=self._db)
        return queryset

    def ultimos_dias(self, tiempo):
        from django.utils import timezone
        from datetime import timedelta
        tiempo_dias = timezone.now() - timedelta(days=tiempo)
        return self.get_queryset().todos().filter(fechatg__gte=tiempo_dias)

    def busquedas(self, criterio):
        return self.get_queryset().filter(
            Q(observacion__icontains=criterio) | Q(usuario__username__icontains=criterio)
        )


class Diario(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    observacion = models.TextField()
    fechatg = models.DateTimeField(auto_now=False, auto_now_add=False)
    fechapc = models.DateTimeField(auto_now=False, auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True, auto_now_add=False)

    objects = models.Manager()
    objeto = DiarioManager()

    class Meta:
        ordering = ['-fechatg','-fechapc']

    def __str__(self):
        return f'{self.usuario.first_name} {self.usuario.last_name}'


class EstadoAverias(models.Model):
    tipo = models.CharField(max_length=16)

    def __str__(self):
        return self.tipo


class Equipo(models.Model):
    nombre = models.CharField(max_length=32)
    marca = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        return self.nombre


class Municipio(models.Model):
    nombre = models.CharField(max_length=32)

    def __str__(self):
        return self.nombre


class Lugares(models.Model):
    municipio = models.ForeignKey(Municipio, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre


class AveriasQuery(models.QuerySet):
    def pendientes(self):
        return self.filter(estado=1)

    def solucionadas(self):
        return self.filter(estado_id=2)

    def canceladas(self):
        return self.filter(estado_id=3)


class AveriasManager(models.Manager):
    def get_queryset(self):
        return AveriasQuery(self.model, using=self._db)

    def dias_a_mostrar(self, tiempo):
        from django.utils import timezone
        from datetime import timedelta
        tiempo_dias = timezone.now() - timedelta(days=tiempo)
        return self.get_queryset().filter(fechatg__gte=tiempo_dias)

    def pendiente(self):
        return self.get_queryset().pendientes()

    def solucionada(self):
        return self.get_queryset().solucionadas()

    def cancelada(self):
        return self.get_queryset().canceladas()

    def busquedas(self, criterio):
        return self.get_queryset().filter(
            Q(recepcionadopor__username__icontains=criterio) | Q(informadapor__icontains=criterio) |
            Q(lugar__nombre__icontains=criterio) | Q(equipo__nombre__icontains=criterio) |
            Q(causa__icontains=criterio) | Q(descripcion__icontains=criterio)
        )


class Averias(models.Model):
    folio = models.AutoField(primary_key=True)
    fechatg = models.DateTimeField(auto_now=False, auto_now_add=False)
    recepcionadopor = models.ForeignKey(User, on_delete=models.CASCADE)
    informadapor = models.CharField(max_length=64)
    informadoa = models.CharField(max_length=64, blank=True, null=True)
    lugar = models.ForeignKey(Lugares, on_delete=models.CASCADE)
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE)
    causa = models.CharField(max_length=128, null=True, blank=True)
    estado = models.ForeignKey(EstadoAverias, on_delete=models.CASCADE, default=1)
    descripcion = models.TextField(max_length=256)
    # Managers
    objects = models.Manager()
    objetos = AveriasManager()

    def estado_averia(self):
        est = EstadoAverias.objects.filter(estado_id=2)
        self.estado = est[0]
        return self.estado

    def __str__(self):
        return '{}'.format(self.folio)

    class Meta:
        ordering = ['estado', '-fechatg']


class AveriasSolucionadas(models.Model):
    folio = models.OneToOneField(Averias, on_delete=models.CASCADE)
    atendidapor = models.CharField(max_length=64)
    tecnicoguar = models.ForeignKey(User, on_delete=models.CASCADE)
    fechasolucion = models.DateTimeField(auto_now=False, auto_now_add=False)
    fechapc = models.DateTimeField(auto_now=False, auto_now_add=True)
    trabajo = models.TextField(max_length=128)

    class Meta:
        ordering = ['-fechasolucion', '-fechapc']

    def __str__(self):
        return '{}'.format(self.folio)


class AveriasCanceladas(models.Model):
    folio = models.OneToOneField(Averias, on_delete=models.CASCADE)
    fechatg = models.DateTimeField(auto_now=False, auto_now_add=False)
    fechapc = models.DateTimeField(auto_now=False, auto_now_add=True)
    tecnicoguar = models.ForeignKey(User, on_delete=models.CASCADE)
    candeladapor = models.CharField(max_length=64)
    observaciones = models.TextField(max_length=128)

    def __str__(self):
        return '{}'.format(self.folio)
        

class GEE(models.Model):
    idgee = models.CharField(max_length=5)
    marca = models.CharField(max_length=16)
    capacidad = models.PositiveIntegerField()
    entidad = models.CharField(max_length=32)
    organismo = models.CharField(max_length=32)
    empresa = models.CharField(max_length=32)
    provincia = models.CharField(max_length=32)
    municipio = models.CharField(max_length=32)
    fecha_inst = models.DateTimeField(null=True, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['-idgee']

    def __str__(self):
        return f'{self.marca} {self.capacidad} kVA'


class OperacionesGEE(models.Model):
    TIPO_CHOICES = [
        ('1', 'IA'),
        ('2', 'PC'),
        ('3', 'PS'),
        ('4', 'LC'),
        ('5', 'LS'),
    ]
    gee = models.ForeignKey('GEE', on_delete=models.DO_NOTHING)
    fecha_ini = models.DateTimeField(auto_now=False, auto_now_add=False)
    fecha_fin = models.DateTimeField(auto_now=False, auto_now_add=False, editable=False)
    fecha_pc = models.DateTimeField(auto_now=True, null=True, blank=True)
    fecha_up = models.DateTimeField(auto_now=False, auto_now_add=True, null=True, blank=True)
    tipo = models.CharField(max_length=1, choices=TIPO_CHOICES)
    horametro_ini = models.DecimalField(max_digits=7, decimal_places=2)
    horametro_fin = models.DecimalField(max_digits=7, decimal_places=2)
    metro_cont = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    tiempo_trab = models.DecimalField(max_digits=7, decimal_places=2, editable=False)
    combust_cons = models.DecimalField(max_digits=5, decimal_places=1, blank=True)
    combust_exist = models.DecimalField(max_digits=5, decimal_places=1)
    energ_gen = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    observaciones = models.TextField(max_length=254)
    supervisor = models.CharField(max_length=64, default='Aviles', null=True, blank=True)
    tecnico = models.ForeignKey(User, on_delete=models.DO_NOTHING)

    class Meta:
        ordering = ['-id','-fecha_ini']

    def __str__(self):
        return '{} {}'.format(self.fecha_ini, self.fecha_fin)                  
