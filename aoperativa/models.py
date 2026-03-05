# -*- coding: utf-8 -*-
from django.db import models, connections
from django.db.models import F, FilteredRelation, Q

# Create your models here


class Accionese(models.Model):
    id_eadministrativa = models.IntegerField(db_column="Id_EAdministrativa")
    numaccion = models.IntegerField(db_column="NumAccion", primary_key=True)
    tipoaccion = models.CharField(
        db_column="TipoAccion", max_length=3, blank=True, null=True
    )
    tiposubaccion = models.CharField(
        db_column="TipoSubAccion", max_length=1, blank=True, null=True
    )
    fechaintroduccion = models.DateTimeField(
        db_column="FechaIntroduccion", blank=True, null=True
    )
    introducidapor = models.ForeignKey(
        "Personal", db_column="IntroducidaPor", on_delete=models.DO_NOTHING
    )
    eamodificada = models.SmallIntegerField(
        db_column="EAModificada", blank=True, null=True
    )
    accionmodificada = models.IntegerField(
        db_column="AccionModificada", blank=True, null=True
    )
    eadestino = models.SmallIntegerField(db_column="EADestino", blank=True, null=True)
    instalacion = models.CharField(
        db_column="Instalacion", max_length=7, blank=True, null=True
    )
    id_eadministrativa_prov = models.IntegerField(db_column="id_EAdministrativa_Prov")

    class Meta:
        managed = False
        db_table = "AccionesE"
        unique_together = (
            ("id_eadministrativa", "numaccion", "id_eadministrativa_prov"),
        )


class Estructurasadministrativas(models.Model):
    id_eadministrativa = models.AutoField(
        db_column="Id_EAdministrativa", primary_key=True
    )
    nombre = models.CharField(db_column="Nombre", max_length=35, blank=True, null=True)
    dir_calle = models.CharField(
        db_column="Dir_Calle", max_length=40, blank=True, null=True
    )
    dir_numero = models.CharField(
        db_column="Dir_Numero", max_length=7, blank=True, null=True
    )
    dir_entre1 = models.CharField(
        db_column="Dir_Entre1", max_length=40, blank=True, null=True
    )
    dir_entre2 = models.CharField(
        db_column="Dir_Entre2", max_length=40, blank=True, null=True
    )
    dir_barrio = models.CharField(
        db_column="Dir_Barrio", max_length=20, blank=True, null=True
    )
    jefe = models.CharField(db_column="Jefe", max_length=50, blank=True, null=True)
    codigo = models.CharField(db_column="Codigo", max_length=1, blank=True, null=True)
    tipo = models.SmallIntegerField(db_column="Tipo", blank=True, null=True)
    subordinada = models.ForeignKey('self', db_column="Subordinada", blank=True, null=True,
                                    on_delete=models.DO_NOTHING,
                                    related_name='subordinadas')
    n_telefono = models.CharField(
        db_column="N_Telefono", max_length=15, blank=True, null=True
    )
    n_fax = models.CharField(db_column="N_Fax", max_length=15, blank=True, null=True)
    e_mail = models.CharField(db_column="E_Mail", max_length=50, blank=True, null=True)
    km_linea = models.FloatField(db_column="Km_Linea", blank=True, null=True)
    n_consumidores = models.IntegerField(
        db_column="N_Consumidores", blank=True, null=True
    )
    kvainstalados = models.SmallIntegerField(
        db_column="KVAInstalados", blank=True, null=True
    )
    calculado = models.BooleanField(db_column="Calculado")
    pertenecea = models.IntegerField(db_column="PerteneceA", blank=True, null=True)
    estructuraadministrativa = models.SmallIntegerField(
        db_column="EstructuraAdministrativa", blank=True, null=True
    )
    numaccion = models.IntegerField(db_column="NumAccion", blank=True, null=True)
    centro_de_costo = models.IntegerField(
        db_column="Centro_de_costo", blank=True, null=True
    )
    coddireccion = models.IntegerField(blank=True, null=True)
    id_eadireccion = models.SmallIntegerField(
        db_column="Id_EAdireccion", blank=True, null=True
    )
    id_eadministrativa_prov = models.IntegerField(db_column="id_EAdministrativa_Prov")

    def __str__(self):
        return self.nombre

    class Meta:
        managed = False
        db_table = "EstructurasAdministrativas"
        unique_together = (("id_eadministrativa", "id_eadministrativa_prov"),)


class Personal(models.Model):
    nombre = models.CharField(db_column="Nombre", max_length=50)
    id_persona = models.IntegerField(db_column="Id_Persona", primary_key=True)
    numaccion = models.ForeignKey(
        Accionese,
        db_column="numaccion",
        on_delete=models.DO_NOTHING,
        related_name="pe_ac",
    )
    password = models.CharField(
        db_column="Password", max_length=50, blank=True, null=True
    )
    expediente = models.IntegerField(db_column="Expediente", blank=True, null=True)
    id_grupo = models.SmallIntegerField(blank=True, null=True)
    id_eadministrativa = models.IntegerField(
        db_column="id_EAdministrativa", blank=True, null=True
    )
    id_ea_persona = models.IntegerField(
        db_column="id_EA_Persona", blank=True, null=True
    )
    activo = models.BooleanField(db_column="Activo", blank=True, null=True)
    actpass = models.BooleanField(db_column="actPass")
    id_tipopersonal = models.SmallIntegerField(
        db_column="id_tipoPersonal", blank=True, null=True
    )
    cod_subestacion = models.CharField(
        db_column="Cod_subestacion", max_length=7, blank=True, null=True
    )
    id_eadministrativa_prov = models.IntegerField(db_column="id_EAdministrativa_Prov")

    class Meta:
        managed = False
        db_table = "Personal"
        unique_together = (("id_persona", "id_eadministrativa_prov"),)


class VSectores(models.Model):
    id_sector = models.CharField(db_column="Id_Sector", max_length=1, primary_key=True)
    sector = models.CharField(db_column="Sector", max_length=15)

    class Meta:
        managed = False
        db_table = "v_Sectores"


class VClientepriorizado(models.Model):
    codigo = models.CharField(db_column="Codigo", max_length=7, primary_key=True)
    cliente = models.CharField(
        db_column="Cliente", max_length=150, blank=True, null=True
    )
    id_sector = models.ForeignKey(
        "VSectores", db_column="Id_Sector", on_delete=models.DO_NOTHING
    )

    class Meta:
        managed = False
        db_table = "v_Clientepriorizado"


class Capacidades(models.Model):
    id_capacidad = models.SmallAutoField(db_column="Id_Capacidad", primary_key=True)
    capacidad = models.FloatField(db_column="Capacidad", unique=True)
    monofasico = models.BooleanField(db_column="Monofasico")
    trifasico = models.BooleanField(db_column="Trifasico")
    preferidobancos = models.BooleanField(db_column="PreferidoBancos")
    preferidossubdist = models.BooleanField(db_column="PreferidosSubDist")
    preferidosubtrans = models.BooleanField(db_column="PreferidoSubTrans")
    perdidasvaciomonof = models.FloatField(
        db_column="PerdidasVacioMonof", blank=True, null=True
    )
    perdidasvaciotrifas = models.FloatField(
        db_column="PerdidasVacioTrifas", blank=True, null=True
    )
    perdidascortocirc = models.FloatField(
        db_column="PerdidasCortoCirc", blank=True, null=True
    )
    corrientevacio = models.FloatField(
        db_column="CorrienteVacio", blank=True, null=True
    )
    porcientoimpedancia = models.FloatField(
        db_column="PorcientoImpedancia", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "Capacidades"


class Fabricantes(models.Model):
    id_fabricante = models.AutoField(db_column="Id_Fabricante", primary_key=True)
    nombre = models.CharField(db_column="Nombre", max_length=20, blank=True, null=True)
    pais = models.CharField(db_column="Pais", max_length=20, blank=True, null=True)
    direccion = models.CharField(
        db_column="Direccion", max_length=56, blank=True, null=True
    )
    email = models.CharField(db_column="EMail", max_length=20, blank=True, null=True)
    web = models.CharField(db_column="Web", max_length=20, blank=True, null=True)
    estructuraadministrativa = models.SmallIntegerField(
        db_column="EstructuraAdministrativa", blank=True, null=True
    )
    numaccion = models.IntegerField(db_column="NumAccion", blank=True, null=True)
    ftransformadores = models.BooleanField(db_column="FTransformadores")
    fpararrayos = models.BooleanField(db_column="FPararrayos")
    fportafusibles = models.BooleanField(db_column="FPortafusibles")
    ffusibles = models.BooleanField(db_column="FFusibles")
    fdesconectivos = models.BooleanField(db_column="FDesconectivos")
    fcapacitores = models.BooleanField(db_column="FCapacitores")
    fautomatica = models.BooleanField(db_column="FAutomatica")
    fconductores = models.BooleanField(db_column="FConductores")
    fluminarias = models.BooleanField(db_column="FLuminarias")
    flamparas = models.BooleanField(db_column="FLamparas")
    faccesorios = models.BooleanField(db_column="FAccesorios")
    faisladores = models.BooleanField(db_column="FAisladores")
    fequipomedida = models.BooleanField(db_column="FEquipoMedida")
    fequipodealumbrado = models.BooleanField(db_column="FEquipodeAlumbrado")
    ffotocelda = models.BooleanField(db_column="FFotocelda")
    frelevador = models.BooleanField(db_column="FRelevador")
    ftransformadoressub = models.BooleanField(
        db_column="FTransformadoresSub", blank=True, null=True
    )
    fcargadoressub = models.BooleanField(
        db_column="FCargadoresSub", blank=True, null=True
    )
    fbateriassub = models.BooleanField(db_column="FBateriasSub", blank=True, null=True)

    class Meta:
        managed = False
        db_table = "Fabricantes"


class Gruposvoltaje(models.Model):
    id_grupovoltaje = models.AutoField(primary_key=True)
    tprimaria1 = models.FloatField(db_column="TPrimaria1")
    tprimaria2 = models.FloatField(db_column="TPrimaria2", blank=True, null=True)
    tsecundaria1 = models.FloatField(db_column="TSecundaria1")
    tsecundaria2 = models.FloatField(db_column="Tsecundaria2", blank=True, null=True)
    monofasico = models.BooleanField(blank=True, null=True)
    trifasico = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "GruposVoltaje"


class Transformadores(models.Model):
    id_eadministrativa = models.SmallIntegerField(db_column="Id_EAdministrativa")
    id_transformador = models.IntegerField(
        db_column="Id_Transformador", primary_key=True
    )
    numaccion = models.ForeignKey(
        Accionese,
        db_column="NumAccion",
        on_delete=models.DO_NOTHING,
        related_name="tran_ac",
    )
    codigo = models.CharField(db_column="Codigo", max_length=7)
    numemp = models.CharField(db_column="Numemp", max_length=10, blank=True, null=True)
    id_capacidad = models.ForeignKey(
        Capacidades, db_column="Id_Capacidad", on_delete=models.DO_NOTHING
    )
    simbolotaps = models.CharField(
        db_column="SimboloTaps", max_length=15, blank=True, null=True
    )
    id_voltajeprim = models.SmallIntegerField(
        db_column="Id_VoltajePrim", blank=True, null=True
    )
    fase = models.CharField(db_column="Fase", max_length=3, blank=True, null=True)
    noserie = models.CharField(
        db_column="NoSerie", max_length=15, blank=True, null=True
    )
    necesidademitida = models.BooleanField(db_column="NecesidadEmitida")
    ce = models.CharField(db_column="CE", max_length=11, blank=True, null=True)
    posicionbanco = models.CharField(
        db_column="PosicionBanco", max_length=12, blank=True, null=True
    )
    estadooperativo = models.CharField(
        db_column="EstadoOperativo", max_length=1, blank=True, null=True
    )
    tapencontrado = models.SmallIntegerField(
        db_column="TapEncontrado", blank=True, null=True
    )
    tapdejado = models.SmallIntegerField(db_column="TapDejado", blank=True, null=True)
    numfase = models.SmallIntegerField(db_column="NumFase", blank=True, null=True)
    ultaccionver = models.IntegerField(db_column="UltAccionVer", blank=True, null=True)
    pertenecea = models.SmallIntegerField(db_column="PerteneceA", blank=True, null=True)
    id_voltaje_secun = models.SmallIntegerField(
        db_column="Id_Voltaje_Secun", blank=True, null=True
    )
    nseccion = models.SmallIntegerField(db_column="NSeccion", blank=True, null=True)
    numero = models.SmallIntegerField(db_column="Numero", blank=True, null=True)
    tipoalimentacion = models.CharField(
        db_column="Tipoalimentacion", max_length=50, blank=True, null=True
    )
    nverificado = models.BooleanField(db_column="NVerificado")
    marca = models.CharField(db_column="Marca", max_length=12, blank=True, null=True)
    annofabricacion = models.SmallIntegerField(
        db_column="AñoFabricacion", blank=True, null=True
    )
    id_fabricante = models.ForeignKey(
        Fabricantes, db_column="Id_Fabricante", on_delete=models.DO_NOTHING
    )
    frecuencia = models.SmallIntegerField(db_column="Frecuencia", blank=True, null=True)
    id_corrienten = models.SmallIntegerField(
        db_column="Id_CorrienteN", blank=True, null=True
    )
    tipoenfriamiento = models.CharField(
        db_column="TipoEnfriamiento", max_length=4, blank=True, null=True
    )
    polaridadgrupo = models.CharField(
        db_column="PolaridadGrupo", max_length=15, blank=True, null=True
    )
    impedancia = models.FloatField(db_column="Impedancia", blank=True, null=True)
    autoprotegido = models.BooleanField(
        db_column="Autoprotegido", blank=True, null=True
    )
    id_grupovoltaje = models.ForeignKey(
        Gruposvoltaje, db_column="id_GrupoVoltaje", on_delete=models.DO_NOTHING
    )
    peso = models.FloatField(db_column="Peso", blank=True, null=True)
    pesoaislante = models.FloatField(db_column="PesoAislante", blank=True, null=True)
    cuatrobushingsecundario = models.BooleanField(
        db_column="CuatroBushingSecundario", blank=True, null=True
    )
    unbushingprimario = models.BooleanField(
        db_column="UnBushingPrimario", blank=True, null=True
    )
    tercero = models.BooleanField(db_column="Tercero")

    class Meta:
        managed = False
        db_table = "Transformadores"
        unique_together = (("id_eadministrativa", "id_transformador"),)


class Bancotransformadores(models.Model):
    codigo = models.CharField(db_column="Codigo", primary_key=True, max_length=7)
    codigoantiguo = models.CharField(
        db_column="CodigoAntiguo", max_length=7, blank=True, null=True
    )
    calle = models.CharField(db_column="Calle", max_length=20, blank=True, null=True)
    numero = models.CharField(db_column="Numero", max_length=6, blank=True, null=True)
    entrecalle1 = models.CharField(
        db_column="Entrecalle1", max_length=20, blank=True, null=True
    )
    entrecalle2 = models.CharField(
        db_column="Entrecalle2", max_length=20, blank=True, null=True
    )
    barriopueblo = models.CharField(
        db_column="BarrioPueblo", max_length=25, blank=True, null=True
    )
    sucursal = models.SmallIntegerField(db_column="Sucursal", blank=True, null=True)
    seccionalizador = models.CharField(
        db_column="Seccionalizador", max_length=7, blank=True, null=True
    )
    circuito = models.CharField(
        db_column="Circuito", max_length=7, blank=True, null=True
    )
    conexion = models.SmallIntegerField(db_column="Conexion", blank=True, null=True)
    id_eadministrativa = models.SmallIntegerField(
        db_column="Id_EAdministrativa", blank=True, null=True
    )
    numaccion = models.IntegerField(db_column="NumAccion", blank=True, null=True)
    id_voltajesalida = models.IntegerField(
        db_column="Id_VoltajeSalida", blank=True, null=True
    )
    tiposalida = models.CharField(
        db_column="TipoSalida", max_length=15, blank=True, null=True
    )
    id_voltajeprimario = models.IntegerField(
        db_column="Id_VoltajePrimario", blank=True, null=True
    )
    pertenecea = models.IntegerField(db_column="PerteneceA", blank=True, null=True)
    estadooperativo = models.CharField(db_column="EstadoOperativo", max_length=1)
    id_tipocarga = models.SmallIntegerField(
        db_column="Id_TipoCarga", blank=True, null=True
    )
    coddireccion = models.IntegerField(blank=True, null=True)
    id_eadireccion = models.SmallIntegerField(
        db_column="Id_EAdireccion", blank=True, null=True
    )
    id_seccion = models.ForeignKey(
        "Mallaseccionesdecarga", db_column="Id_Seccion", on_delete=models.DO_NOTHING
    )
    paralelo = models.BooleanField(db_column="Paralelo", blank=True, null=True)
    clientepriorizado = models.BooleanField(db_column="ClientePriorizado")

    class Meta:
        managed = False
        db_table = "BancoTransformadores"


class Bloquesmanip(models.Model):
    id_bloque = models.CharField(db_column="Id_Bloque", primary_key=True, max_length=36)
    nombre = models.CharField(db_column="Nombre", max_length=150)
    tipo = models.IntegerField(db_column="Tipo")
    id_usuario = models.IntegerField(db_column="Id_Usuario")
    cerrado = models.BooleanField(db_column="Cerrado", blank=True, null=True)
    visible = models.BooleanField(db_column="Visible", blank=True, null=True)
    fallada = models.CharField(db_column="Fallada", max_length=7, blank=True, null=True)
    causa = models.SmallIntegerField(db_column="Causa", blank=True, null=True)
    subcausa = models.SmallIntegerField(db_column="Subcausa", blank=True, null=True)
    nivel_voltaje = models.SmallIntegerField(
        db_column="Nivel_Voltaje", blank=True, null=True
    )
    fecha = models.DateTimeField(db_column="Fecha", blank=True, null=True)
    modosecuencia = models.BooleanField(db_column="ModoSecuencia")
    norepetirvl = models.BooleanField(db_column="NoRepetirVL")

    class Meta:
        managed = False
        db_table = "BloquesManip"


class LineasswitchingManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def afect_cliente_desc(self, fechai="", fechaf="", codigo=""):
        qs = (
            self.get_queryset()
            .annotate(
                M1=FilteredRelation(
                    "id_bloque__manipulaciones__id_bloque",
                    condition=(
                            Q(id_bloque=F("id_bloque__manipulaciones__id_bloque"))
                            & Q(id_bloque=F("id_bloque__manipulaciones__id_bloque"))
                    ),
                )
            )
            .annotate(
                M2=FilteredRelation(
                    "id_bloque__manipulaciones__id_bloque",
                    condition=(
                            Q(id_bloque=F("id_bloque__manipulaciones__id_bloque"))
                            & Q(id_bloque=F("id_bloque__manipulaciones__id_bloque"))
                    ),
                )
            )
            .select_related()
            .filter(
                Q(desconectivo=codigo)
                & (
                        Q(M1__manipulaciones__horafecha__date__gte=fechai)
                        & Q(M1__manipulaciones__horafecha__date__lte=fechaf)
                )
            )
            .values(
                "id_bloque",
                "desconectivo",
                "M1__manipulaciones__horafecha",
                "vlnum",
                "observaciones",
            )
        )
        return qs

    def lineas_switching(self, fechai, fechaf, ltachada, bestado, btipo, despachador, posicion):
        if not isinstance(bestado, (list, tuple)):
            bestado = [bestado]
        if not isinstance(btipo, (list, tuple)):
            btipo = [btipo]
        if not isinstance(despachador, (list, tuple)):
            despachador = [despachador]
        if not isinstance(posicion, (list, tuple)):
            posicion = [posicion]

        bestado_placeholders = ",".join(["%s"] * len(bestado))
        btipo_placeholders = ",".join(["%s"] * len(btipo))
        despachador_placeholders = ",".join(["%s"] * len(despachador))
        posicion_placeholders = ",".join(["%s"] * len(posicion))
        params = [*bestado, *btipo, ltachada, fechai, fechaf, fechai, fechaf, *despachador, *despachador, *posicion, *posicion]

        query = f"""
                WITH BloquesFiltrados AS (
                    SELECT Id_Bloque,Nombre AS Bnombre,Cerrado as Estado,Tipo,Causa,Subcausa,Fecha,Fallada
                    FROM dbo.BloquesManip
                    WHERE Cerrado IN ({bestado_placeholders})
                      AND Tipo IN ({btipo_placeholders})
                ),
                BloquesLineas AS(
                      SELECT b.Id_Bloque, b.Bnombre,b.Estado,b.Tipo,b.Causa,b.Subcausa,b.Fecha,b.Fallada,
                        l.Id_LineaSwitching,
                        l.Desconectivo,
                        l.Relevador,
                        l.Fase,
                        l.TarjetaAlto,
                        l.VLNum,
                        l.Recerro,
                        l.MW,
                        l.Observaciones
                      FROM BloquesFiltrados b 
                      INNER JOIN dbo.LineasSwitching l
                        ON l.Id_Bloque = b.Id_Bloque 
                     WHERE l.Tachada = %s
            
                ),
                Aperturas AS (
                    SELECT m.Id_Bloque,
                        m.Id_LineaSwitching,
                        m.Id_Usuario,
                        m.Id_Posicion,
                        m.HoraFecha AS Abierto,
                        ROW_NUMBER() OVER (
                            PARTITION BY m.Id_LineaSwitching
                            ORDER BY m.HoraFecha
                        ) AS Secuencia
                    FROM dbo.Manipulaciones m
            
                    WHERE (CAST(m.HoraFecha AS DATE) BETWEEN %s AND %s) AND (m.Accion = 1)
                ),
                Cierres AS (
                    SELECT
                        m.Id_Bloque,
                        m.Id_LineaSwitching,
                        m.Id_Usuario,
                        m.Id_Posicion,
                        m.HoraFecha AS Cerrado,
                        ROW_NUMBER() OVER (
                            PARTITION BY m.Id_LineaSwitching
                            ORDER BY m.HoraFecha
                        ) AS Secuencia
                    FROM  dbo.Manipulaciones m
                    WHERE  (CAST(m.HoraFecha AS DATE) BETWEEN %s AND %s) AND (m.Accion = 2)
                      
                ),
                Parejas AS (
                    SELECT
                        CASE WHEN a.id_bloque IS NULL THEN c.Id_Bloque ELSE a.Id_Bloque END AS id_bloque, 
                        CASE WHEN a.Id_LineaSwitching IS NULL THEN c.Id_LineaSwitching ELSE a.Id_LineaSwitching END AS Id_LineaSwitching,
                        a.Id_Usuario AS Id_user_a,
                        c.Id_Usuario AS Id_user_c,
                        a.Id_Posicion AS Id_posic_a,
                        c.Id_Posicion AS Id_posic_c, 
                        COALESCE(
                        a.Abierto,  -- Cierre secuencial
                        (  -- Búsqueda manual solo cuando falta
                            SELECT TOP 1 m.HoraFecha
                            FROM dbo.Manipulaciones AS m
                            INNER JOIN dbo.LineasSwitching AS l1
                                ON l1.Id_LineaSwitching = m.Id_LineaSwitching
                                AND l1.Id_Bloque = m.Id_Bloque
                            WHERE
                                m.HoraFecha < c.Cerrado
                                AND m.Accion = 1
                                AND m.Id_Bloque=c.Id_Bloque
                                AND m.Id_LineaSwitching=c.Id_LineaSwitching
                            ORDER BY m.HoraFecha ASC
                        )
                        ) AS Abierto,
                        COALESCE(
                        c.Cerrado,  -- Cierre secuencial
                        (  -- Búsqueda manual solo cuando falta
                            SELECT TOP 1 m.HoraFecha
                            FROM dbo.Manipulaciones AS m
                            INNER JOIN dbo.LineasSwitching AS l2
                                ON l2.Id_LineaSwitching = m.Id_LineaSwitching
                                AND l2.Id_Bloque = m.Id_Bloque
                            WHERE
                                m.HoraFecha > a.Abierto
                                AND m.Accion = 2
                                AND m.Id_Bloque=a.Id_Bloque
                                AND m.Id_LineaSwitching=a.Id_LineaSwitching
                            ORDER BY m.HoraFecha ASC
                        )
                        ) AS Cerrado
                    FROM Aperturas a
                    FULL OUTER JOIN Cierres c
                        ON a.Id_Bloque = c.Id_Bloque
                        AND a.Id_LineaSwitching = c.Id_LineaSwitching
                )
                
                SELECT BL.Id_Bloque, 
                        BL.Bnombre,
                        BL.Estado,
                        BL.Tipo,
                        BL.Causa,
                        BL.Subcausa,
                        BL.Fallada,
                        BL.Fecha,
                        BL.Id_LineaSwitching,
                        BL.Desconectivo,
                        BL.Relevador,
                        BL.Fase,
                        P.Abierto,
                        CASE when P.Cerrado is null then '1900-01-01 00:00:00.000' else P.Cerrado end as Cerrado,
                        BL.TarjetaAlto,
                        BL.VLNum,
                        BL.Recerro,
                        BL.MW,
                        p.Id_user_a,
                        p.Id_user_c,
                        p.Id_posic_a,
                        p.Id_posic_c,
                        BL.Observaciones
                    FROM BloquesLineas BL
                    INNER JOIN Parejas P ON P.id_bloque = BL.Id_Bloque AND P.Id_LineaSwitching = BL.Id_LineaSwitching
                    WHERE (P.Id_user_a IN ({despachador_placeholders}) OR P.Id_user_c IN ({despachador_placeholders}))
                        AND (P.Id_posic_a IN ({posicion_placeholders}) OR P.Id_posic_c IN ({posicion_placeholders}))
                    ORDER BY BL.Fecha   
                """

        with connections['apagon_db'].cursor() as cursor:
            cursor.execute(query, params)
            columns = [col[0] for col in cursor.description]

            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    def lineas_switching_despachadores(self, fechai, fechaf):
        params=[fechai, fechaf]
        query="""
            SELECT DISTINCT P.Id_Persona, P.Nombre FROM dbo.Manipulaciones M
            INNER JOIN dbo.Personal AS P ON P.Id_Persona=M.Id_Usuario
            WHERE CAST(HoraFecha AS DATE) BETWEEN %s AND %s
        """

        with connections['apagon_db'].cursor() as cursor:
            cursor.execute(query, params)
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def lineas_switching_posiciones(self, fechai, fechaf):
        params=[fechai, fechaf]
        query="""
            SELECT DISTINCT P.Id_Posicion, P.Posicion FROM dbo.Manipulaciones M
            INNER JOIN dbo.PosicionesSwitching AS P ON P.Id_Posicion=M.Id_Posicion
            WHERE CAST(HoraFecha AS DATE) BETWEEN %s AND %s
        """

        with connections['apagon_db'].cursor() as cursor:
            cursor.execute(query, params)
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]


class Lineasswitching(models.Model):
    id_lineaswitching = models.IntegerField(
        db_column="Id_LineaSwitching", primary_key=True
    )
    id_bloque = models.ForeignKey(
        "Bloquesmanip",
        db_column="Id_Bloque",
        max_length=36,
        on_delete=models.DO_NOTHING,
    )
    desconectivo = models.CharField(
        db_column="Desconectivo", max_length=7, blank=True, null=True
    )
    relevador = models.CharField(
        db_column="Relevador", max_length=500, blank=True, null=True
    )
    fase = models.CharField(db_column="Fase", max_length=3, blank=True, null=True)
    tarjetaalto = models.CharField(
        db_column="TarjetaAlto", max_length=5, blank=True, null=True
    )
    vlnum = models.TextField(db_column="VLNum", blank=True, null=True)
    recerro = models.IntegerField(db_column="Recerro", blank=True, null=True)
    mw = models.FloatField(db_column="MW", blank=True, null=True)
    observaciones = models.TextField(db_column="Observaciones", blank=True, null=True)
    enarrastre = models.BooleanField(db_column="EnArrastre", blank=True, null=True)
    tachada = models.BooleanField(db_column="Tachada")
    idusuarioarrastre = models.IntegerField(blank=True, null=True)
    causa = models.SmallIntegerField(db_column="Causa", blank=True, null=True)
    subcausa = models.SmallIntegerField(db_column="Subcausa", blank=True, null=True)
    modificadapor = models.IntegerField(
        db_column="ModificadaPor", blank=True, null=True
    )
    tipocausa = models.SmallIntegerField(db_column="TipoCausa", blank=True, null=True)
    ordenvisual = models.IntegerField(db_column="ordenVisual", blank=True, null=True)

    objects = models.Manager()
    ls_manager = LineasswitchingManager()

    class Meta:
        managed = False
        db_table = "LineasSwitching"
        unique_together = (("id_lineaswitching", "id_bloque"),)


class Posicionesswitching(models.Model):
    id_posicion = models.SmallIntegerField(db_column="Id_Posicion", primary_key=True)
    posicion = models.CharField(
        db_column="Posicion", max_length=50, blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "PosicionesSwitching"
        

class Manipulaciones(models.Model):
    id_manip = models.IntegerField(db_column="Id_Manip", primary_key=True)
    id_lineaswitching = models.ForeignKey(
        "Lineasswitching", db_column="Id_LineaSwitching", on_delete=models.DO_NOTHING
    )
    id_bloque = models.ForeignKey(
        "Bloquesmanip",
        db_column="Id_Bloque",
        max_length=36,
        on_delete=models.DO_NOTHING,
    )
    desconectivo = models.CharField(db_column="Desconectivo", max_length=20)
    horafecha = models.DateTimeField(db_column="HoraFecha")
    accion = models.IntegerField(db_column="Accion")
    anulada = models.BooleanField(db_column="Anulada", blank=True, null=True)
    id_usuario = models.IntegerField(db_column="Id_Usuario")
    clientes = models.IntegerField(db_column="Clientes", blank=True, null=True)
    cambiomanual = models.BooleanField(db_column="Cambiomanual")
    id_usuariocambio = models.IntegerField(
        db_column="Id_UsuarioCambio", blank=True, null=True
    )
    id_posicion = models.SmallIntegerField(
        db_column="Id_Posicion", blank=True, null=True
    )
    fechacambiada = models.DateTimeField(
        db_column="FechaCambiada", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "Manipulaciones"
        unique_together = (("id_manip", "id_lineaswitching", "id_bloque"),)


class Mallasecciones(models.Model):
    id_seccion = models.CharField(
        db_column="Id_Seccion", primary_key=True, max_length=36
    )
    codigosubsistema = models.CharField(db_column="CodigoSubsistema", max_length=7)
    tipo = models.SmallIntegerField(db_column="Tipo")
    id_eadministrativa = models.SmallIntegerField(
        db_column="Id_EAdministrativa", blank=True, null=True
    )
    alimentador = models.CharField(
        db_column="Alimentador", max_length=7, blank=True, null=True
    )
    id_modbus = models.BigIntegerField(db_column="Id_Modbus", blank=True, null=True)
    energizada = models.BooleanField(db_column="Energizada", blank=True, null=True)

    class Meta:
        managed = False
        db_table = "MallaSecciones"


class Mallaseccionesdecarga(models.Model):
    id_seccion = models.OneToOneField(
        "Mallasecciones",
        db_column="Id_Seccion",
        primary_key=True,
        on_delete=models.DO_NOTHING,
    )
    cargaminima = models.FloatField(db_column="CargaMinima")
    cargamedia = models.FloatField(db_column="CargaMedia")
    cargamaxima = models.FloatField(db_column="CargaMaxima")
    clientesfasea = models.SmallIntegerField(db_column="ClientesFaseA")
    clientesfaseb = models.SmallIntegerField(db_column="ClientesFaseB")
    clientesfasec = models.SmallIntegerField(db_column="ClientesFaseC")
    clientestrifasicos = models.SmallIntegerField(db_column="ClientesTrifasicos")
    kmestimados = models.FloatField(db_column="KmEstimados")
    kmreales = models.FloatField(db_column="kmReales")

    class Meta:
        managed = False
        db_table = "MallaSeccionesDeCarga"


class TIUManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def afec_clente_sub(self, fechai="", fechaf="", codigo=""):
        qs = (
            self.get_queryset()
            .annotate(
                L=FilteredRelation("id_l1", condition=(Q(id_b1=F("L__id_bloque"))))
            )
            .annotate(
                M1=FilteredRelation(
                    "id_manip1",
                    condition=(
                            Q(id_l1=F("M1__id_lineaswitching"))
                            & Q(id_b1=F("M1__id_bloque"))
                    ),
                )
            )
            .annotate(
                M2=FilteredRelation(
                    "id_manip2",
                    condition=(
                            Q(id_l2=F("M2__id_lineaswitching"))
                            & Q(id_b2=F("M2__id_bloque"))
                    ),
                )
            )
            .select_related("id_l1", "id_l2", "id_manip1", "id_manip2", "id_seccion")
            .filter(
                Q(id_seccion__id_seccion__codigosubsistema="CE1627")
                & Q(M1__accion=1)
                & Q(M2__accion=2)
                & (Q(fecha__date__gte="2024-02-12") & Q(fecha__date__lte="2024-02-14"))
            )
            .values(
                "M1__desconectivo",
                "M1__horafecha",
                "M2__horafecha",
                "tiempo",
                "L__vlnum",
                "L__observaciones",
                # 'id_seccion__id_seccion__codigosubsistema'
            )
        )
        # print(qs.query)
        return qs

    def afect_cliente_banco(self, fechai="", fechaf="", codigo=""):
        qs = (
            self.get_queryset()
            .annotate(
                L=FilteredRelation("id_l1", condition=(Q(id_b1=F("L__id_bloque"))))
            )
            .annotate(
                M1=FilteredRelation(
                    "id_manip1",
                    condition=(
                            Q(id_l1=F("M1__id_lineaswitching"))
                            & Q(id_b1=F("M1__id_bloque"))
                    ),
                )
            )
            .annotate(
                M2=FilteredRelation(
                    "id_manip2",
                    condition=(
                            Q(id_l2=F("M2__id_lineaswitching"))
                            & Q(id_b2=F("M2__id_bloque"))
                    ),
                )
            )
            .select_related("id_l1", "id_l2", "id_manip1", "id_manip2", "id_seccion")
            .filter(
                Q(id_seccion__bancotransformadores__codigo__exact="CE1627")
                & Q(M1__accion=1)
                & Q(M2__accion=2)
                & (Q(fecha__date__gte="2024-02-12") & Q(fecha__date__lte="2024-02-14"))
            )
            .values(
                "M1__desconectivo",
                "M1__horafecha",
                "M2__horafecha",
                "tiempo",
                "L__vlnum",
                "L__observaciones",
            )
        )
        return qs


class Tiu(models.Model):
    id_seccion = models.OneToOneField(
        "Mallaseccionesdecarga",
        db_column="id_Seccion",
        primary_key=True,
        on_delete=models.DO_NOTHING,
    )
    id_manip1 = models.ForeignKey(
        "Manipulaciones",
        db_column="id_Manip1",
        related_name="abierto",
        on_delete=models.DO_NOTHING,
    )
    id_l1 = models.ForeignKey(
        "Lineasswitching",
        db_column="id_L1",
        related_name="tlinea_lsw",
        on_delete=models.DO_NOTHING,
    )
    id_b1 = models.ForeignKey(
        "Lineasswitching",
        db_column="id_B1",
        max_length=36,
        related_name="tbloque_lsw",
        on_delete=models.DO_NOTHING,
    )
    fasesafectadas = models.CharField(
        db_column="fasesAfectadas", max_length=3, blank=True, null=True
    )
    id_manip2 = models.ForeignKey(
        "Manipulaciones",
        db_column="id_Manip2",
        related_name="cerrado",
        on_delete=models.DO_NOTHING,
    )
    id_l2 = models.IntegerField(db_column="id_L2")
    id_b2 = models.CharField(db_column="id_B2", max_length=36, blank=True, null=True)
    fasesrestauradas = models.CharField(
        db_column="fasesRestauradas", max_length=3, blank=True, null=True
    )
    clientes_afectados = models.IntegerField(db_column="clientes_Afectados")
    tiempo = models.FloatField()
    codigosubsistema = models.CharField(db_column="codigoSubsistema", max_length=7)
    tiu_subsistema = models.FloatField(db_column="TIU_Subsistema")
    id_ea = models.IntegerField(db_column="id_EA")
    tiu_ea = models.FloatField(db_column="TIU_EA")
    id_eap = models.IntegerField(db_column="id_EAP")
    tiu_eap = models.FloatField(db_column="TIU_EAP")
    fecha = models.DateTimeField()

    objects = models.Manager()
    afec_cliente_priorizado = TIUManager()

    class Meta:
        managed = False
        db_table = "TIU"
        unique_together = (("id_seccion", "id_manip1", "id_l1", "id_b1"),)


class Causas(models.Model):
    tipo = models.SmallIntegerField(db_column="Tipo")
    id_causa = models.SmallIntegerField(db_column="Id_Causa", primary_key=True)
    causa = models.CharField(db_column="Causa", max_length=50)

    class Meta:
        managed = False
        db_table = "Causas"
        unique_together = (("tipo", "id_causa"),)


class Equiposdannados(models.Model):
    id_eadministrativa = models.ForeignKey(
        Accionese,
        db_column="Id_EAdministrativa",
        on_delete=models.DO_NOTHING,
        related_name="eq_ea",
    )
    numaccion = models.OneToOneField(
        Accionese,
        db_column="NumAccion",
        on_delete=models.CASCADE,
        primary_key=True,
        related_name="eqd_ace",
    )
    equipo = models.CharField(db_column="Equipo", max_length=15, blank=True, null=True)
    instalacion = models.CharField(db_column="Instalacion", max_length=7)
    pertenecea = models.SmallIntegerField(db_column="PerteneceA", blank=True, null=True)
    procesado = models.BooleanField()
    informadopor = models.ForeignKey(
        Personal,
        db_column="InformadoPor",
        on_delete=models.DO_NOTHING,
        related_name="ed_per",
    )
    fecha = models.DateTimeField(db_column="Fecha", blank=True, null=True)
    hora = models.DateTimeField(db_column="Hora", blank=True, null=True)
    fase = models.CharField(db_column="Fase", max_length=3, blank=True, null=True)
    causapreeliminar = models.ForeignKey(
        Causas, db_column="Causapreeliminar", on_delete=models.DO_NOTHING,
        related_name='causap'
    )
    tipodannio = models.BooleanField(db_column="Tipodaño")
    id_fabricante = models.IntegerField(
        db_column="Id_Fabricante", blank=True, null=True
    )
    id_capacidad = models.IntegerField(db_column="Id_Capacidad", blank=True, null=True)
    causadefinitiva = models.ForeignKey(
        Causas, db_column="CausaDefinitiva", on_delete=models.DO_NOTHING,
        related_name='causad'
    )
    id_voltajesec = models.IntegerField(
        db_column="Id_VoltajeSec", blank=True, null=True
    )
    id_voltajeprim = models.IntegerField(
        db_column="Id_VoltajePrim", blank=True, null=True
    )
    estado = models.CharField(db_column="Estado", max_length=1, blank=True, null=True)
    observaciones = models.CharField(
        db_column="Observaciones", max_length=5000, blank=True, null=True
    )
    subcausa = models.SmallIntegerField(db_column="SubCausa", blank=True, null=True)
    id_eaequipo = models.IntegerField(db_column="Id_EAEquipo")
    id_equipo = models.ForeignKey(
        Transformadores, db_column="Id_Equipo", on_delete=models.DO_NOTHING
    )
    msrepl_tran_version = models.CharField(max_length=36)
    rowguid = models.CharField(max_length=36)
    id_eadministrativa_prov = models.IntegerField(db_column="id_EAdministrativa_Prov")
    id_eventoclimatologico = models.IntegerField(
        db_column="Id_EventoClimatologico", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "EquiposDañados"
        unique_together = (
            ("id_eadministrativa", "numaccion", "id_eadministrativa_prov"),
        )


class Quejas(models.Model):
    id_eadministrativa = models.IntegerField(
        db_column="Id_EAdministrativa",
    )
    numaccion = models.OneToOneField(
        Accionese, db_column="NumAccion", on_delete=models.DO_NOTHING
    )
    folio = models.IntegerField(db_column="Folio", primary_key=True)
    fecha = models.DateTimeField(db_column="Fecha", blank=True, null=True)
    informante = models.CharField(
        db_column="Informante", max_length=30, blank=True, null=True
    )
    telefono = models.CharField(
        db_column="Telefono", max_length=10, blank=True, null=True
    )
    descripcion = models.CharField(
        db_column="Descripcion", max_length=5000, blank=True, null=True
    )
    caract_principal = models.SmallIntegerField(
        db_column="Caract_Principal", blank=True, null=True
    )
    prioridad = models.BooleanField(db_column="Prioridad")
    sucursal = models.ForeignKey(Estructurasadministrativas, db_column="Sucursal", on_delete=models.DO_NOTHING)
    zona = models.SmallIntegerField(db_column="Zona", blank=True, null=True)
    dircalle = models.CharField(
        db_column="DirCalle", max_length=40, blank=True, null=True
    )
    dirnumero = models.CharField(
        db_column="DirNumero", max_length=10, blank=True, null=True
    )
    direntre1 = models.CharField(
        db_column="DirEntre1", max_length=40, blank=True, null=True
    )
    direntre2 = models.CharField(
        db_column="DirEntre2", max_length=40, blank=True, null=True
    )
    dirbarrio = models.CharField(
        db_column="DirBarrio", max_length=500, blank=True, null=True
    )
    hora = models.DateTimeField(db_column="Hora", blank=True, null=True)
    tipo = models.SmallIntegerField(db_column="Tipo", blank=True, null=True)
    coddireccion = models.IntegerField(blank=True, null=True)
    id_eadireccion = models.SmallIntegerField(
        db_column="Id_EAdireccion", blank=True, null=True
    )
    recepcionadapor = models.SmallIntegerField(
        db_column="RecepcionadaPor", blank=True, null=True
    )
    causaprobable = models.SmallIntegerField(
        db_column="CausaProbable", blank=True, null=True
    )
    codcli = models.CharField(db_column="Codcli", max_length=13, blank=True, null=True)
    analizada = models.BooleanField(db_column="Analizada", blank=True, null=True)
    alimentacioncliente = models.CharField(
        db_column="AlimentacionCliente", max_length=7, blank=True, null=True
    )
    id_eadministrativa_prov = models.IntegerField(db_column="id_EAdministrativa_Prov")
    referencia = models.CharField(max_length=5000)
    foliointernet = models.CharField(db_column="folioInternet", max_length=500)
    esexterna = models.BooleanField(db_column="esExterna")

    # @property
    # def fechahora(self):
    #     return datetime.combine(self.fecha, self.hora)

    class Meta:
        managed = False
        db_table = "Quejas"
        unique_together = (
            ("id_eadministrativa", "numaccion", "id_eadministrativa_prov"),
            ("id_eadministrativa", "numaccion", "fecha", "id_eadministrativa_prov"),
        )


class Quejaspendientesolucion(models.Model):
    id_eadministrativa = models.ForeignKey(Estructurasadministrativas, db_column='Id_EAdministrativa',
                                           on_delete=models.DO_NOTHING)
    numaccion = models.ForeignKey(Accionese, db_column='NumAccion', on_delete=models.DO_NOTHING)
    folio = models.OneToOneField(Quejas, db_column='Folio', on_delete=models.DO_NOTHING, primary_key=True)
    operario = models.ForeignKey(Personal, db_column='Operario', on_delete=models.DO_NOTHING, related_name='p_oper')
    despachador = models.ForeignKey(Personal, db_column='Despachador', on_delete=models.DO_NOTHING,
                                    related_name='p_desp')
    fechaoperario = models.DateTimeField(db_column='FechaOperario', blank=True, null=True)
    horaoperario = models.DateTimeField(db_column='HoraOperario', blank=True, null=True)
    fechainicio = models.DateTimeField(db_column='FechaInicio', blank=True, null=True)
    horainicio = models.DateTimeField(db_column='HoraInicio', blank=True, null=True)
    voltaje = models.SmallIntegerField(db_column='Voltaje', blank=True, null=True)
    causa = models.SmallIntegerField(db_column='Causa', blank=True, null=True)
    subcausa = models.SmallIntegerField(db_column='Subcausa', blank=True, null=True)
    observaciones = models.CharField(db_column='Observaciones', max_length=250, blank=True, null=True)
    instalacion = models.CharField(max_length=7, blank=True, null=True)
    id_eadministrativa_prov = models.IntegerField(db_column='id_EAdministrativa_Prov', blank=True, null=True)
    ueb = models.IntegerField(db_column='UEB', blank=True, null=True)
    rowguid = models.CharField(max_length=36)
    msrepl_tran_version = models.CharField(max_length=36)

    class Meta:
        managed = False
        db_table = 'QuejasPendienteSolucion'
        unique_together = (('id_eadministrativa', 'numaccion'),)


class Quejasprocesadas(models.Model):
    id_eadministrativa = models.OneToOneField(
        Estructurasadministrativas,
        db_column="Id_EAdministrativa",
        on_delete=models.DO_NOTHING,
    )
    numaccion = models.IntegerField(db_column="NumAccion")
    folio = models.OneToOneField(
        Quejas, db_column="Folio", on_delete=models.DO_NOTHING, primary_key=True
    )
    operario = models.IntegerField(db_column="Operario", blank=True, null=True)
    despachador = models.IntegerField(db_column="Despachador", blank=True, null=True)
    fechaoperario = models.DateTimeField(
        db_column="Fechaoperario", blank=True, null=True
    )
    horaoperario = models.DateTimeField(db_column="Horaoperario", blank=True, null=True)
    fechainicio = models.DateTimeField(db_column="Fechainicio", blank=True, null=True)
    horainicio = models.DateTimeField(db_column="Horainicio", blank=True, null=True)
    fechafin = models.DateTimeField(db_column="Fechafin", blank=True, null=True)
    horafin = models.DateTimeField(db_column="Horafin", blank=True, null=True)
    trabajo = models.CharField(
        db_column="Trabajo", max_length=5000, blank=True, null=True
    )
    causa = models.IntegerField(db_column="Causa", blank=True, null=True)
    subcausa = models.IntegerField(db_column="Subcausa", blank=True, null=True)
    voltaje = models.SmallIntegerField(db_column="Voltaje", blank=True, null=True)
    circuito = models.CharField(
        db_column="Circuito", max_length=7, blank=True, null=True
    )
    clientes = models.IntegerField(db_column="Clientes", blank=True, null=True)
    id_eadministrativa_prov = models.IntegerField(db_column="id_EAdministrativa_Prov")

    class Meta:
        managed = False
        db_table = "QuejasProcesadas"
        unique_together = (
            ("id_eadministrativa", "numaccion", "id_eadministrativa_prov"),
            ("id_eadministrativa", "numaccion", "fechafin", "id_eadministrativa_prov"),
        )
