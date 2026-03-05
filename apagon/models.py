import datetime as dt
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import pytz
import sqlalchemy
from django.db import connections, models
from django.db.models import Case, CharField, Count, F, Q, Sum, Value, When, Window
from django.db.models.functions import DenseRank
from django.urls import reverse
from django.utils import timezone

from apagon.utils import conn
from regimenes.models import Personal

from .managers import ApApagonQuerySet


class ApOrdenesdnc(models.Model):
    fecha = models.DateTimeField(
        db_column="Fecha",
        primary_key=True,
    )
    id_usuario = models.ForeignKey(
        Personal,
        db_column="Id_Usuario",
        on_delete=models.DO_NOTHING,
    )
    accion = models.IntegerField(
        db_column="Accion",
        blank=True,
        null=True,
    )
    mw = models.FloatField(
        db_column="MW",
        blank=True,
        null=True,
    )
    total_mw = models.FloatField(
        db_column="Total_MW",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "ap_OrdenesDNC"

    def __str__(self):
        return f"{self.fecha} - {self.accion}"


class ApCircuitosManagers(models.Manager):
    def get_queryset(self):
        return super().get_queryset().exclude(idcircuitop=136)

    def ciudad(self):
        return self.get_queryset().filter(Q(circuito33__isnull=True) | Q(circuito33=""))

    def campo(self):
        return self.get_queryset().filter(circuito33__isnull=False)

    def apagables(self):
        return self.get_queryset().filter(apagable=True)

    def noapagables(self):
        return self.get_queryset().filter(apagable=False)

    def ctos33(self):
        idcu = Window(
            expression=DenseRank(),
            partition_by=[F("circuito33")],
            order_by=F("idcircuitop").desc(),
        )
        return self.get_queryset().only("circuito33").annotate(idcu=idcu)

    def ctosp(self):
        return self.get_queryset().only("circuitop")

    def ctos_tot(self):
        return self.get_queryset().aggregate(ctos_tot=Count("idcircuitop"))["ctos_tot"]

    def clie_tot(self):
        return self.get_queryset().aggregate(clie_tot=Sum("clientes", default=0))[
            "clie_tot"
        ]


class ApCircuitos(models.Model):
    idcircuitop = models.IntegerField(
        db_column="idcircuitop",
        unique=True,
        primary_key=True,
    )
    idprov = models.CharField(
        max_length=3,
        db_column="idprov",
        blank=True,
    )
    circuito33 = models.CharField(
        max_length=5,
        db_column="circuito33",
        blank=True,
    )
    bloque = models.SmallIntegerField(db_column="bloque", blank=True, null=True)
    circuitop = models.CharField(max_length=5, db_column="circuitop")
    clientes = models.IntegerField(db_column="clientes", blank=True, null=True)
    zonaafectada = models.TextField(
        db_column="zonaafectada",
        blank=True,
    )
    apagable = models.BooleanField(db_column="apagable", blank=True, null=True)

    objects = models.Manager()
    circuitos = ApCircuitosManagers()

    class Meta:
        managed = False
        db_table = "ap_circuitos"
        ordering = ("circuito33",)

    def __str__(self):
        return f"{self.circuito33}"

    def get_absolute_url(self):
        return reverse("apagon:ctos_apagables", args=[self.circuitop])


class VCurvaapagonManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().exclude(idcircuitop=136)

    def curva_prov(self):
        fecha = timezone.localtime(timezone.now())
        habana_tz = pytz.timezone("America/Havana")
        hora = str(fecha.astimezone(habana_tz).hour)
        hora_s = str((timedelta(hours=1) + fecha.astimezone(habana_tz)).hour)
        return (
            self.get_queryset()
            .filter(apagable=True)
            .aggregate(curvat_ha=Sum(f"h{hora}"), curvat_hs=Sum(f"h{hora_s}"))
        )

    def cargas_horarios(self):
        qs = VCurvaapagon.objects.exclude(idcircuitop=136).select_related("idcircuitop")
        df = pd.DataFrame(qs.values())
        df["circuito33"] = df["circuito33"].apply(lambda x: "" if (x is None) else x)
        df["madrugada"] = df.loc[:, "h0":"h5"].max(axis=1)
        df["dia"] = df.loc[:, "h6":"h17"].max(axis=1)
        df["pico"] = df.loc[:, "h18":"h23"].max(axis=1)
        df = df.loc[:, ("circuito33", "circuitop", "madrugada", "dia", "pico")]
        df["circuito33"] = df["circuito33"].apply(
            lambda x: "Ciudad" if (x == "") else x,
        )

        choises = (
            df["circuitop"],
            df["circuitop"],
            df["circuitop"],
            df["circuitop"],
            df["circuitop"],
            df["circuitop"],
        )
        conditions = [
            df["circuitop"] == "Sola   D409",
            df["circuitop"] == "Minas 1   M562",
            df["circuitop"] == "Senado  D404",
            df["circuitop"] == "Imias Y545",
            df["circuitop"] == "La Jagua  D1069",
            df["circuitop"] == "Ignacio Y-349",
        ]

        df.loc[:, ("circuito33",)] = np.select(conditions, choises, df["circuito33"])

        mask_ciudad = df["circuito33"] == "Ciudad"
        df_ciudad: pd.DataFrame = df.loc[mask_ciudad].loc[
            :,
            (
                "circuitop",
                "madrugada",
                "dia",
                "pico",
            ),
        ]

        df_campo = df.loc[~mask_ciudad].loc[
            :,
            (
                "circuito33",
                "madrugada",
                "dia",
                "pico",
            ),
        ]

        suma_m = df_campo.groupby("circuito33")["madrugada"].sum()
        suma_d = df_campo.groupby("circuito33")["dia"].sum()
        suma_p = df_campo.groupby("circuito33")["pico"].sum()
        df_campo.loc[:, "madrugada"] = df["circuito33"].map(suma_m)
        df_campo.loc[:, "dia"] = df["circuito33"].map(suma_d)
        df_campo.loc[:, "pico"] = df["circuito33"].map(suma_p)
        df_campo: pd.DataFrame = df_campo.drop_duplicates("circuito33")

        df_ciudad = df_ciudad.rename(columns={"circuitop": "circuito"})
        df_campo = df_campo.rename(columns={"circuito33": "circuito"})
        df_final = pd.concat([df_ciudad, df_campo])

        return df_final

    def v_cargaapagon(self):
        query = """ Select * from v_CargaApagon where Bloque = 'TOTAL' """

        with connections["apagon_db"].cursor() as cursor:
            cursor.execute(query)
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row, strict=False)) for row in cursor.fetchall()]


class VCurvaapagon(models.Model):
    bloque = models.IntegerField(db_column="Bloque", blank=True, null=True)
    idcircuitop = models.OneToOneField(
        "ApCircuitos",
        models.DO_NOTHING,
        db_column="idcircuitop",
        to_field="idcircuitop",
        primary_key=True,
    )
    circuito33 = models.CharField(
        db_column="Circuito33",
        max_length=200,
        blank=True,
    )
    circuitop = models.CharField(db_column="CircuitoP", max_length=200)
    apagable = models.BooleanField(db_column="Apagable")
    fecha = models.DateTimeField()
    h0 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h1 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h2 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h3 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h4 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h5 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h6 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h7 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h8 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h9 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h10 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h11 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h12 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h13 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h14 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h15 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h16 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h17 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h18 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h19 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h20 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h21 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h22 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h23 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)

    objects = models.Manager()
    curvas = VCurvaapagonManager()

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = "v_CurvaApagon"

    def __str__(self):
        return str(self.idcircuitop)


class ApCurvasManagers(models.Manager):
    def get_queryset(self):
        return super().get_queryset().exclude(idcircuitop__circuitop=0)

    def curvas(self):
        idcu = Window(
            expression=DenseRank(),
            partition_by=[F("idcircuitop")],
            order_by=F("fecha").desc(),
        )
        q1 = (
            ApCurvas.objects.select_related("idcircuitop")
            .defer(
                "idcircuitop__idprov",
                "idcircuitop__clientes",
                "idcircuitop__zonaafectada",
            )
            .annotate(idcu=idcu)
        )
        curvas = q1.filter(idcu=1)
        return curvas


class ApCurvas(models.Model):
    idcircuitop = models.OneToOneField(
        "ApCircuitos",
        models.DO_NOTHING,
        db_column="idcircuitop",
        to_field="idcircuitop",
        primary_key=True,
    )
    fecha = models.DateTimeField(blank=True, null=True)
    idprov = models.CharField(
        max_length=3,
        blank=True,
    )
    h0 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h1 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h2 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h3 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h4 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h5 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h6 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h7 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h8 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h9 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h10 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h11 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h12 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h13 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h14 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h15 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h16 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h17 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h18 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h19 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h20 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h21 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h22 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h23 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)

    objects = models.Manager()
    circuitos = ApCurvasManagers()

    def __str__(self):
        return str(self.idcircuitop)


class ApApagonManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def ahora(self):
        fecha = timezone.localtime(timezone.now())
        habana_tz = pytz.timezone("America/Havana")
        fechacerrado = str(fecha.astimezone(habana_tz).date())
        hora = str(fecha.astimezone(habana_tz).hour)
        hora_s = str((timedelta(hours=1) + fecha.astimezone(habana_tz)).hour)

        case1 = Case(
            When(idcircuitop__circuito33__isnull=True, then=Value("")),
            default="idcircuitop__circuito33",
            output_field=CharField(),
        )

        qs_d = (
            self.get_queryset()
            .select_related("idcircuitop")
            .filter(Q(fechacierre__isnull=True) | Q(fechacierre__date=fechacerrado))
            .values(
                "idapagon",
                "idcircuitop__bloque",
                "idcircuitop__circuitop",
                "idcircuitop__clientes",
                "fecharetiro",
                "fechacierre",
                "mwafectados",
            )
            .annotate(mwafectados_xc=F(f"idcircuitop__vcurvaapagon__h{hora}"))
            .annotate(mwafectados_xc_hs=F(f"idcircuitop__vcurvaapagon__h{hora_s}"))
            .annotate(circuito33=case1)
        )
        return qs_d

    def ahora_switching(self):
        """
        Consulta los apagones activos con sus curvas de consumo horario.

        Returns:
            pd.DataFrame: DataFrame con las columnas:
                - Nombre: Nombre del apagón
                - Abierto: Fecha/hora de apertura
                - Cerrado: Fecha/hora de cierre (NULL para activos)
                - h0-h23: Valores horarios de consumo
        """
        # Generar columnas horarias dinámicamente
        hour_columns = ", ".join([f"vcau.h{i}" for i in range(24)])

        sql = """
            WITH abiertos AS (SELECT tra.Nombre, tra.Desconectivo, tra.Abierto, tra.MW,
                vcau.h0, vcau.h1, vcau.h2, vcau.h3, vcau.h4, vcau.h5, vcau.h6, 
                vcau.h7, vcau.h8, vcau.h9, vcau.h10, vcau.h11, vcau.h12, 
                vcau.h13, vcau.h14, vcau.h15, vcau.h16, vcau.h17, vcau.h18, 
                vcau.h19, vcau.h20, vcau.h21, vcau.h22, vcau.h23
            FROM  TResApagon tra 
                INNER JOIN  v_CurvaApagonUlt vcau ON tra.Codigo = vcau.codigo
                INNER JOIN dbo.BloquesManip AS bm ON bm.Id_Bloque= tra.Bloque AND bm.Cerrado=0
            WHERE tra.Cerrado IS NULL),
            con_comprobados AS (
                SELECT * FROM abiertos 
                WHERE (abiertos.Nombre = 'Y-102' AND EXISTS(SELECT 1 FROM abiertos WHERE abiertos.Nombre = 'Y-316' ))
                        OR (abiertos.Nombre = 'Y-410' AND EXISTS(SELECT 1 FROM abiertos WHERE abiertos.Nombre = 'Y-283' ))
            ),
			fecha_cierre AS (
				SELECT 
				Desconectivo,
				MAX(Cerrado) as UltimaFechaCierre
				FROM TResApagon
				WHERE Cerrado IS NOT NULL
				GROUP BY Desconectivo
			)
            SELECT a.*, fc.UltimaFechaCierre 
            FROM abiertos a
            inner join fecha_cierre as fc on fc.Desconectivo=a.Desconectivo
            WHERE a.Nombre NOT IN('Y-410','Y-102')
            UNION ALL
            SELECT cc.*, fc.UltimaFechaCierre 
            FROM con_comprobados cc
            inner join fecha_cierre as fc on fc.Desconectivo=cc.Desconectivo
        """
        try:
            return pd.read_sql(sql, con=conn())
        except Exception as e:
            print(f"Error al ejecutar la consulta: {e}")
            raise

    def ahora_switching_cerrados(self):
        """Consulta los circuitos, que se pueden apagar y estan cerrados en el switching."""
        # Generar columnas horarias dinámicamente
        hour_columns = ", ".join([f"vcau.h{i}" for i in range(24)])

        sql = """
            WITH Abiertos AS (
                    SELECT
                       TRA. Bloque,
                        TRA.LineaSW,
                        TRA.Codigo,
                        TRA.Nombre,
                        TRA.Desconectivo,
                        TRA.MW,
                        TRA.Abierto,
                        isnull(TRA.Cerrado,GETDATE())as Cerrado,
                        ROW_NUMBER() OVER (PARTITION BY Desconectivo ORDER BY Abierto DESC) AS OrdenPorDesconectivo
                    FROM TResApagon TRA
                    inner join BloquesManip BM on TRA.Bloque=BM.Id_Bloque and BM.Cerrado=0
                    where (TRA.Cerrado is null) and (DATEDIFF(DAY, TRA.Abierto, GETDATE())<= 182 )
                ),
                FCerrados33 as(
                    SELECT
                     Desconectivo ,
                      MAX(TRA.Cerrado) AS FMaxCierre
                    FROM TResApagon TRA
                    WHERE TRA.Desconectivo not IN(
                    SELECT DISTINCT Desconectivo FROM Abiertos
                    ) and (DATEDIFF(DAY, TRA.Cerrado, GETDATE())<= 182 )
                    Group BY  Desconectivo
                ),
                Cerrados33 as(
                Select TRA.Codigo,TRA.Nombre,FC.Desconectivo,TRA.MW,TRA.Abierto,FC.FMaxCierre as Cerrado,
                    vcau.h0, vcau.h1, vcau.h2, vcau.h3, vcau.h4, vcau.h5, vcau.h6,
                    vcau.h7, vcau.h8, vcau.h9, vcau.h10, vcau.h11, vcau.h12,
                    vcau.h13, vcau.h14, vcau.h15, vcau.h16, vcau.h17, vcau.h18,
                    vcau.h19, vcau.h20, vcau.h21, vcau.h22, vcau.h23
                from TResApagon TRA
                 INNER JOIN  dbo.v_CurvaApagonUlt vcau ON TRA.Codigo = vcau.codigo
                 inner JOIN FCerrados33 FC on FC.Desconectivo=TRA.Desconectivo and FC.FMaxCierre=TRA.Cerrado
                )

                Select * From Cerrados33
        --order by Abierto desc
        """
        try:
            return pd.read_sql(sql, con=conn())
        except Exception as e:
            print(f"Error al ejecutar la consulta: {e}")
            raise

    def lista_apagados(self, fechai: timezone.datetime, fechaf: timezone.datetime):
        return (
            self.get_queryset()
            .select_related("idcircuitop")
            .filter(
                Q(fecharetiro__range=[fechai, fechaf])
                | Q(fechacierre__range=[fechai, fechaf])
            )
            .values(
                "idcircuitop__circuito33",
                "idcircuitop__bloque",
                "idcircuitop__circuitop",
                "fecharetiro",
                "fechacierre",
                "mwafectados",
                "idapagon",
                "idcircuitop__clientes",
                "idcircuitop__zonaafectada",
            )
        )

    def estadisticas_tiempos_sw(self, fechai, fechaf, dias):
        fechahi = str(dt.datetime.combine(fechai, dt.time.min))
        fechahf = str(dt.datetime.combine(fechaf, dt.time.max))[:-7]

        query = sqlalchemy.text("""
                WITH Apagon as(
                    Select TRA.Bloque,
                    TRA.LineaSW,
                    TRA.Codigo,
                    TRA.Nombre,
                    Case when TRA.Desconectivo='2400' then '3255' when TRA.Desconectivo='3515' then '3100' when TRA.Desconectivo='3646' then '3545' else  TRA.Desconectivo end as Desconectivo,
                    TRA.MW,
                    TRA.Abierto,
                    ISNULL(TRA.Cerrado,GETDATE()) as Cerrado,
                    Case when CONVERT(DATETIME, TRA.Abierto, 103)<= :FechaH1 then :FechaH1 else  TRA.Abierto end as FechaAbrir,
                    Case when CONVERT(DATETIME, TRA.Cerrado, 103)>= :FechaH24 then :FechaH24 when TRA.Cerrado is null and :FechaH24 < getdate() then :FechaH24 when TRA.Cerrado is null and :FechaH24 >= getdate() then getdate() else TRA.Cerrado end as FechaCerrar,
                    round(DATEDIFF(mi,Case when CONVERT(DATETIME, TRA.Abierto, 103)<= :FechaH1 then :FechaH1 else  TRA.Abierto end,Case when CONVERT(DATETIME, TRA.Cerrado, 103)>= :FechaH24  then :FechaH24  when TRA.Cerrado is null and :FechaH24 < getdate() then :FechaH24 when TRA.Cerrado is null and :FechaH24 >= getdate() then getdate() else TRA.Cerrado end),0,1) as Minutos,

                    case when EA1.Id_EAdministrativa=66 then 'CIUDAD' else 'CAMPO' end as TipoBloque
                    From TResApagon TRA
                    INNER join InstalacionDesconectivos ID on TRA.Desconectivo=ID.Codigo
                    inner join EstructurasAdministrativas EA on EA.Id_EAdministrativa =ID.Sucursal
                    inner join EstructurasAdministrativas EA1 on EA.Subordinada =EA1.Id_EAdministrativa

                    WHERE TRA.Desconectivo not like 'Y102' and
                     (
                     ((TRA.Cerrado is NULL) and Year(Abierto)=YEAR(GETDATE()) and MONTH(Abierto)=MONTH(GETDATE()) and (CONVERT(nvarchar(10), TRA.Abierto, 102) <= CONVERT(nvarchar(10), CONVERT(DATETIME, :FechaFD, 103), 102)))
                     OR ((CONVERT(nvarchar(10), CONVERT(DATETIME,TRA.Abierto, 103), 102) >= CONVERT(nvarchar(10), CONVERT(DATETIME,:FechaID, 103), 102)) AND (CONVERT(nvarchar(10), CONVERT(DATETIME,TRA.Cerrado, 103), 102) <= CONVERT(nvarchar(10), CONVERT(DATETIME,:FechaFD, 103), 102)))
                     OR ((CONVERT(nvarchar(10), CONVERT(DATETIME,TRA.Abierto, 103), 102) <= CONVERT(nvarchar(10), CONVERT(DATETIME,:FechaID, 103), 102)) AND (CONVERT(nvarchar(10), CONVERT(DATETIME,TRA.Cerrado, 103), 102) >= CONVERT(nvarchar(10), CONVERT(DATETIME,:FechaID, 103), 102)))
                     OR ((CONVERT(nvarchar(10), CONVERT(DATETIME,TRA.Abierto, 103), 102) <= CONVERT(nvarchar(10), CONVERT(DATETIME,:FechaFD, 103), 102)) AND (CONVERT(nvarchar(10), CONVERT(DATETIME,TRA.Cerrado, 103), 102) >= CONVERT(nvarchar(10), CONVERT(DATETIME,:FechaFD, 103), 102)))
                    )
                    ),
                    TiemposApagon AS(
                    Select
                    A.Codigo,
                    A.Nombre,
                    A.Desconectivo,
                    A.TipoBloque,
                    SUM(A.Minutos) as TpoTotalM,
                    SUM(A.Minutos)/:Dias as TpoPromD,
                    Max(A.Minutos)as TpoMax,
                    Min(A.Minutos)as TpoMin,
                    Count(*) as CantAfect
                    From Apagon A
                    GROUP BY     A.Codigo,A.Nombre,A.Desconectivo,A.TipoBloque
                    )
                Select * From TiemposApagon
         """)
        try:
            return pd.read_sql_query(
                sql=query,
                con=conn(),
                params={
                    "FechaID": fechai,
                    "FechaFD": fechaf,
                    "FechaH1": fechahi,
                    "FechaH24": fechahf,
                    "Dias": dias,
                },
            )
        except Exception as e:
            print(f"Error al ejecutar la consulta: {e}")
            raise

    def mw_apagados(self, bloque: int | None = None):
        if bloque is not None:
            mws = (
                self.ahora()
                .filter(Q(fechacierre__isnull=True), Q(idcircuitop__bloque=bloque))
                .aggregate(mws=Sum("mwafectados_xc", default=0))["mws"]
            )
        else:
            mws = (
                self.ahora()
                .filter(Q(fechacierre__isnull=True))
                .aggregate(mws=Sum("mwafectados_xc", default=0))["mws"]
            )
        return mws

    def tiempos_abto_cerrado(self, fechai, fechaf):
        # Ajustar fechas para búsqueda ampliada
        fechai = dt.datetime.combine(fechai, dt.time.min)
        fechaf = dt.datetime.combine(fechaf, dt.time.max)
        fechaqi = str(fechai - dt.timedelta(days=5))
        fechaqf = str(fechaf + dt.timedelta(days=5))[:-7]
        fechai_str = str(fechai)
        fechaf_str = str(fechaf)[:-7]
        params = (
            fechaqi,
            fechaqf,
            fechaqi,
            fechaqf,
            fechaqi,
            fechaqf,
            fechai_str,
            fechaf_str,
            fechai_str,
            fechaf_str,
            fechai_str,
            fechaf_str,
        )

        query = """
        WITH EventosOrdenados AS (
            SELECT
                Bloque,
                LineaSW,
                Codigo,
                Nombre,
                Desconectivo,
                MW,
                Abierto,
                Cerrado,
                ROW_NUMBER() OVER (PARTITION BY Desconectivo ORDER BY Abierto DESC) AS OrdenPorDesconectivo
            FROM TResApagon
            where (Abierto between %s and  %s) or (Cerrado between %s and  %s) or ( Abierto<= %s and  Cerrado >=%s )
            ),
            EventosOrden AS (
                SELECT
                    e1.Bloque,
                    e1.LineaSW,
                    e1.Codigo,
                    e1.Nombre,
                    e1.Desconectivo,
                    e1.MW,
                    e1.Abierto,
                    CASE
                        WHEN e1.Cerrado IS NULL THEN
                           -- CONVERT(VARCHAR, DATEADD(SECOND, DATEDIFF(SECOND, e1.Abierto, GETDATE()), 0), 108)
                            CAST('1900-01-01 00:00:00' as DATETIME)
                        ELSE
                          --  CONVERT(VARCHAR, DATEADD(SECOND, DATEDIFF(SECOND, e1.Abierto, e1.Cerrado), 0), 108)
                            e1.Cerrado
                    END AS Cerrado,
                    -- Tiempo de afectación usando CONVERT
                    CASE
                        WHEN e1.Cerrado IS NULL THEN
                           -- CONVERT(VARCHAR, DATEADD(SECOND, DATEDIFF(SECOND, e1.Abierto, GETDATE()), 0), 108)
                            DATEDIFF(MINUTE, e1.Abierto, GETDATE())
                        ELSE
                          --  CONVERT(VARCHAR, DATEADD(SECOND, DATEDIFF(SECOND, e1.Abierto, e1.Cerrado), 0), 108)
                            DATEDIFF(MINUTE, e1.Abierto, e1.Cerrado)
                    END AS TiempoAfectacion,
                    -- Tiempo con servicio usando CONVERT
                    CASE
                        WHEN e1.Cerrado IS NULL THEN
                            0
                        WHEN e2.Abierto IS NULL THEN
                            0
                        ELSE
                             DATEDIFF(MINUTE, e1.Cerrado, e2.Abierto)
                    END AS TiempoServicio

                FROM EventosOrdenados e1
                LEFT JOIN EventosOrdenados e2 ON
                    e1.Desconectivo = e2.Desconectivo AND
                    e1.OrdenPorDesconectivo = e2.OrdenPorDesconectivo + 1

                    )

                  Select * from   EventosOrden

                where (Abierto between %s and  %s) or (Cerrado between %s and  %s) or ( Abierto<= %s and  Cerrado >=%s )
                ORDER BY Desconectivo, Abierto DESC;    
        """

        try:
            # Pasar los 4 parámetros en el orden correcto
            return pd.read_sql(query, connections["apagon_db"], params=params)
        except Exception as e:
            print(f"Error al ejecutar la consulta: {e}")
            raise


class ApApagon(models.Model):
    idapagon = models.IntegerField(db_column="idapagon", primary_key=True)
    idprov = models.CharField(db_column="idprov", max_length=3)
    fecharetiro = models.DateTimeField(db_column="fecharetiro")
    fechacierre = models.DateTimeField(
        db_column="fechacierre",
        blank=True,
        null=True,
    )
    idcircuitop = models.ForeignKey(
        "ApCircuitos",
        models.DO_NOTHING,
        db_column="idcircuitop",
        to_field="idcircuitop",
    )
    mwafectados = models.DecimalField(
        db_column="mwafectados",
        max_digits=6,
        decimal_places=2,
        blank=True,
        null=True,
    )
    observaciones = models.TextField(
        db_column="observaciones",
        blank=True,
    )
    id_usuario = models.IntegerField(
        db_column="id_usuario",
        blank=True,
        null=True,
    )
    id_usuariocerrado = models.IntegerField(
        db_column="id_usuariocerrado",
        blank=True,
        null=True,
    )
    abiertopor = models.BooleanField(
        db_column="abiertopor",
        blank=True,
        null=True,
    )

    objects = ApApagonQuerySet.as_manager()
    deficit = ApApagonManager()

    class Meta:
        managed = False
        db_table = "ap_apagon"
        ordering = ("-fecharetiro",)


class VCircuitosAapagon(models.Model):
    idprov = models.CharField(
        db_column="idProv",
        max_length=3,
        blank=True,
    )
    bloque = models.SmallIntegerField(db_column="Bloque", blank=True, null=True)
    municipio = models.CharField(
        db_column="Municipio",
        max_length=200,
    )
    circuito33 = models.CharField(
        db_column="Circuito33",
        max_length=200,
        blank=True,
    )
    circuitop = models.CharField(
        db_column="CircuitoP", max_length=200, blank=True, primary_key=True
    )
    zona = models.TextField(db_column="ZonaAfectada")
    clientes = models.IntegerField(db_column="Clientes", blank=True, null=True)
    apagable = models.BooleanField(db_column="Apagable")

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = "v_CircuitosAApagon"


class VCargaapagon(models.Model):
    bloque = models.CharField(db_column="Bloque", max_length=15, primary_key=True)
    h0 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h1 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h2 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h3 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h4 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h5 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h6 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h7 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h8 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h9 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h10 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h11 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h12 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h13 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h14 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h15 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h16 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h17 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h18 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h19 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h20 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h21 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h22 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    h23 = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = "v_CargaApagon"


class VActualapagonManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def actual(self):
        return self.get_queryset().filter(fechacierre__isnull=True)

    def cerradodia(self):
        return self.get_queryset().filter(fechacierre__isnull=False)


class VActualapagon(models.Model):
    id = models.SmallIntegerField(db_column="id", primary_key=True)
    idapagon = models.BigIntegerField(db_column="idapagon")
    idprov = models.CharField(db_column="idprov", max_length=3)
    idcircuitop = models.IntegerField(db_column="idcircuitop", blank=True, null=True)
    bloque = models.IntegerField(db_column="bloque", blank=True, null=True)
    circuito33 = models.CharField(
        db_column="circuito33",
        max_length=200,
        blank=True,
    )
    circuitop = models.CharField(
        db_column="circuitop",
        max_length=200,
        blank=True,
    )
    mwafectados = models.DecimalField(
        db_column="mwafectados",
        max_digits=6,
        decimal_places=2,
        blank=True,
        null=True,
    )
    fecharetiro = models.DateTimeField(db_column="fecharetiro")
    fechacierre = models.DateTimeField(
        db_column="fechacierre",
        blank=True,
        null=True,
    )
    codigosub = models.CharField(
        db_column="codigosub",
        max_length=7,
        blank=True,
    )
    veces_a = models.SmallIntegerField(db_column="veces_a")
    tiempo_total = models.DurationField(db_column="tiempo_total")
    mw_total = models.SmallIntegerField(db_column="mw_total")

    class Meta:
        managed = False
        db_table = "v_ActualApagon"

    objects = models.Manager()
    deficit = VActualapagonManager()

    @property
    def tiempo_a(self):
        f_cierre = self.fechacierre or None
        if self.fechacierre is None:
            f_cierre = datetime.now().replace(tzinfo=pytz.UTC)
        t_abierto = f_cierre - self.fecharetiro
        return t_abierto

    @property
    def t_total(self):
        return self.tiempo_total * 1000000 * 60


class VActualmunapagon(models.Model):
    idprov = models.CharField(
        db_column="idprov",
        max_length=200,
        blank=True,
    )
    idea = models.SmallIntegerField(db_column="idea", primary_key=True)
    nombre = models.CharField(
        db_column="nombre",
        max_length=200,
        blank=True,
    )
    mwtotal = models.FloatField(db_column="mwtotal")

    class Meta:
        managed = False
        db_table = "v_ActualMunicipiosApagon"


class VUltaperapagonManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def ciudad(self, hora: str = "6"):
        return (
            self.get_queryset()
            .filter(circuito33="ciudad")
            .only("bloque", "circuito33", "idcircuitop", "minutos", "tiempoua")
            .annotate(mw_xc=F(f"idcircuitop__vcurvaapagon__h{hora}"))
        )

    def campo(self, hora: str = "18"):
        return (
            self.get_queryset()
            .exclude(circuito33="ciudad")
            .only("bloque", "circuito33", "idcircuitop", "minutos", "tiempoua")
            .annotate(mw_xc=F(f"idcircuitop__vcurvaapagon__h{hora}"))
        )

    def ciudad_campo(self, hora: str = "6"):
        return (
            self.get_queryset()
            .only("bloque", "circuito33", "idcircuitop", "minutos", "fechacierre")
            .annotate(mw_xc=F(f"idcircuitop__vcurvaapagon__h{hora}"))
        )

    def mw_cerrados(self, bloque: int = None):
        havana_tz = pytz.timezone("America/Havana")
        fecha = (
            timezone.localtime(timezone.now())
            .astimezone(havana_tz)
            .replace(tzinfo=None)
        )
        hora = str(fecha.astimezone(havana_tz).hour)

        if bloque is not None:
            mws = (
                self.ciudad_campo(hora)
                .filter(bloque=bloque)
                .aggregate(mws=Sum("mw_xc", default=0))["mws"]
            )
        else:
            mws = self.ciudad_campo(hora).aggregate(mws=Sum("mw_xc", default=0))["mws"]
        return mws


class VUltaperapagon(models.Model):
    idcircuitop = models.OneToOneField(
        ApCircuitos,
        on_delete=models.DO_NOTHING,
        db_column="idCircuitoP",
    )
    id = models.SmallIntegerField(db_column="id", primary_key=True)
    rango = models.SmallIntegerField(db_column="rango")
    idprov = models.CharField(
        db_column="idprov",
        max_length=200,
        blank=True,
    )
    circuitop = models.CharField(
        db_column="CircuitoP",
        max_length=200,
        blank=True,
    )
    circuito33 = models.CharField(
        db_column="Circuito33",
        max_length=200,
        blank=True,
    )
    bloque = models.SmallIntegerField(db_column="Bloque")
    codigosub = models.CharField(
        db_column="CodigoSUB",
        max_length=200,
        blank=True,
    )
    fechacierre = models.DateTimeField(
        db_column="FechaCierre",
        blank=True,
    )
    minutos = models.SmallIntegerField(db_column="Minutos")
    tiempoua = models.SmallIntegerField(db_column="tiempoua")

    class Meta:
        managed = False
        db_table = "v_UltimaAperturaApagon"

    objects = models.Manager()
    con_servicio = VUltaperapagonManager()


class ApHorariosManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()


class ApHorarios(models.Model):
    id_horario = models.IntegerField(db_column="Id_Horario", primary_key=True)
    nombre = models.CharField(
        db_column="Nombre",
        max_length=50,
        blank=True,
    )
    orden = models.IntegerField(db_column="Orden")
    desde = models.IntegerField(
        db_column="Desde",
        blank=True,
        null=True,
    )
    hasta = models.IntegerField(
        db_column="Hasta",
        blank=True,
        null=True,
    )
    visible = models.BooleanField(
        db_column="Visible",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "ap_Horarios"

    objects = models.Manager()
    rot_horarios = ApHorariosManager()


class ApRotacionordenManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def horario_bloque(self):
        return (
            self.get_queryset().select_related("id_horario").filter(Q(fecha__month=10))
        )

    def get_bloque(self, mes, anio):
        with connections["apagon_db"].cursor() as cursor:
            cursor.execute(
                f"EXEC [dbo].[Web_ListarApagonPlan] @Mes = {mes}, @Anio = {anio}"
            )
            rows = cursor.fetchall()
            return [
                {
                    "fecha": row[0],
                    "H1": row[1],
                    "H2": row[2],
                    "H3": row[3],
                    "H4": row[4],
                    "H5": row[5],
                }
                for row in rows
            ]

    def get_plan_circuito(self):
        with connections["apagon_db"].cursor() as cursor:
            cursor.execute(f"EXEC [dbo].[Web_ListarApagonPlanCircuitos]")
            rows = cursor.fetchall()
            return [
                {"bloque": row[0], "circuitop": row[1], "estado": row[3]}
                for row in rows
            ]

    def get_anios(self):
        with connections["apagon_db"].cursor() as cursor:
            cursor.execute(
                "SELECT DISTINCT YEAR(fecha) AS fecha  FROM dbo.ap_RotacionOrden"
            )
            rows = cursor.fetchall()
            return [{"anio": row[0]} for row in rows]

    def get_meses(self, anio):
        with connections["apagon_db"].cursor() as cursor:
            cursor.execute(
                f"SELECT DISTINCT MONTH(fecha) AS fecha  FROM dbo.ap_RotacionOrden where YEAR(fecha)={anio} order by fecha"
            )
            rows = cursor.fetchall()
            # return [{'mes': row[0]} for row in rows]
            return [row[0] for row in rows]


class ApRotacionorden(models.Model):
    fecha = models.DateTimeField(db_column="Fecha", primary_key=True)
    id_bloque = models.IntegerField(db_column="Id_Bloque")
    id_horario = models.ForeignKey(
        ApHorarios, db_column="Id_Horario", on_delete=models.DO_NOTHING
    )
    id_orden = models.IntegerField(
        db_column="Id_Orden",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "ap_RotacionOrden"

    @property
    def year(self):
        return self.fecha.year if self.fecha else None

    objects = models.Manager()
    rot_orden = ApRotacionordenManager()
