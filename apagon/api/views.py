import datetime as dt
import zoneinfo

import numpy as np
import pandas as pd
import pytz
import sqlalchemy
from django.contrib.auth.decorators import login_required
from django.db.models import Count, F, IntegerField, Q, Sum
from django.http import JsonResponse
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView
from rest_framework.response import Response

from apagon.models import (
    ApApagon,
    ApCircuitos,
    VActualmunapagon,
    VCurvaapagon,
    VUltaperapagon,
)
from apagon.serializers import (
    ApActualmunListSerializer,
    ApCurvasListSerializer,
    ApUltaperListSerializer,
)
from apagon.utils import conn, drop_duplicate_33


# Create your views here.
def actual(request):
    mwtot = None
    qs = ApApagon.deficit.actual().values(
        "idcircuitop__circuito33",
        "idcircuitop__bloque",
        "fecharetiro",
        "idcircuitop__circuitop",
        "mw",
    )
    dfqs = pd.DataFrame(qs)
    dfqs.rename(
        columns={
            "idcircuitop__circuito33": "circuito33",
            "idcircuitop__bloque": "bloque",
            "idcircuitop__circuitop": "circuitop",
        },
        inplace=True,
    )
    if dfqs.shape[0] > 0:
        mwtot = dfqs.iloc[:, -1].sum()
    context = {
        "actual": dfqs.to_dict("records"),
        "total": mwtot,
    }
    return render(request, "apagon/actual.html", context)


def curvas(request):
    circuito = request.GET.get("circuito", None)
    try:
        curvas = (
            ApCurvas.circuitos.curvas()
            .exclude(idcircuitop=136)
            .filter(
                Q(idcircuitop__circuito33__icontains=circuito)
                | Q(idcircuitop__circuitop__icontains=circuito)
            )
        )
    except ValueError:
        curvas = ApCurvas.circuitos.curvas().exclude(idcircuitop=136)
    # hor = 0
    # hora = curvas.values(f'h{hor}')

    context = {"curvas": curvas}

    return render(request, "apagon/curvas.html", context)


@login_required()
def curvasAPI(request):
    def request_args(self, **kwargs):
        # parmt=kwargs
        length = int(kwargs.get("length", None)[0])
        start = int(kwargs.get("start", None)[0])
        return {
            "length": length,
            "start": start,
        }

    start = int(request.GET.get("start", None))
    length = int(request.GET.get("length", None))
    curvas = (
        ApCurvas.circuitos.curvas()
        .exclude(idcircuitop=136)
        .values()[start : start + length]
    )
    df_curvas = pd.DataFrame(curvas)
    context = {
        "data": df_curvas.to_dict("records"),
        "start": 0,
        "end": 10,
    }
    # return render(request, "apagon/curvas.html", context)
    return JsonResponse(context)


# @method_decorator(login_required, name="dispatch")
class ApActualListAPIView(ListAPIView):
    def get_queryset(self):
        dtos_apab = ApCircuitos.circuitos.apagables().aggregate(
            cli_apab=Sum("clientes"), cant=Count("idcircuitop")
        )
        dtos_noapab = ApCircuitos.circuitos.noapagables().aggregate(
            cli_noapab=Sum("clientes"), cant=Count("idcircuitop")
        )
        mw_apab = VCurvaapagon.curvas.curva_prov()
        return ApApagon.deficit.ahora(), dtos_apab, dtos_noapab, mw_apab

    def list(self, request, *args, **kwargs):
        qs = self.get_queryset()
        havana_tz = pytz.timezone("America/Havana")
        fecha = (
            timezone.localtime(timezone.now())
            .astimezone(havana_tz)
            .replace(tzinfo=None)
        )

        df = pd.DataFrame(qs[0])
        df = df.rename(
            columns={
                "idcircuitop__circuito33": "circuito33",
                "idcircuitop__bloque": "bloque",
                "idcircuitop__circuitop": "circuitop",
                "idcircuitop__clientes": "clientes",
            }
        )
        if len(df) > 0:
            fechactual = pd.to_datetime(fecha, format="%Y-%m-%d %H:%M")
            df["fecharetiro"] = pd.to_datetime(
                df["fecharetiro"].dt.tz_convert(None), format="%Y-%m-%d %H:%M"
            )
            conteo_cto = df.groupby("circuitop")["circuitop"].count()
            df["conteo_cto"] = df["circuitop"].map(conteo_cto)

            mask_abtos = df["fechacierre"].isnull()
            dfa = df.loc[mask_abtos]
            dfc = df.loc[~mask_abtos]
            dfc.loc[:, ("tiempo",)] = 0
            dfa.loc[:, ("tiempo",)] = 0
            dfa.loc[:, ("tiempo",)] = (fechactual - dfa["fecharetiro"]) // pd.Timedelta(
                minutes=1
            )

            if len(dfc) > 0:
                dfc.loc[:, ("fechacierre",)] = pd.to_datetime(
                    dfc["fechacierre"].dt.tz_convert(None), format="%Y-%m-%d %H:%M"
                )
                dfc.loc[:, ("tiempo",)] = (
                    dfc["fechacierre"] - dfc["fecharetiro"]
                ) // pd.Timedelta(minutes=1)

            df_final = pd.concat([dfa, dfc])

            suma_tiempo = df_final.groupby("circuitop")["tiempo"].sum()
            df_final["total_tiempo"] = df_final["circuitop"].map(suma_tiempo)
            # filtrado de los circuitos cuya fecha es null (abiertos)
            mask_abtos_final = df_final["fechacierre"].isnull()
            df_final = df_final.loc[mask_abtos_final]
            df_final["mwafectados"] = pd.to_numeric(df_final["mwafectados"])
            suma_mw = df_final.groupby("bloque")["mwafectados"].sum()
            suma_mw_xc = df_final.groupby("bloque")["mwafectados_xc"].sum()
            df_final["total_mw_xb"] = df_final["bloque"].map(suma_mw)
            df_final["total_mw_xc_xb"] = df_final["bloque"].map(suma_mw_xc)
            df_final["mwt"] = df_final["mwafectados"].sum()
            df_final["mwt_xc"] = df_final["mwafectados_xc"].sum()
            df_final["mwt_xc_hs"] = df_final["mwafectados_xc_hs"].sum()
            # df_final["circuito33"] = df_final["circuito33"].apply(lambda x: "Ciudad" if x == "" else x)
            df_final["zona"] = df_final["circuito33"].apply(
                lambda x: "Ciudad" if x == "" else "Campo"
            )

            mask_ciudad = df_final["circuito33"] == ""
            df_ciudad = df_final.loc[mask_ciudad]
            df_campo = df_final.loc[~mask_ciudad]
            df_campo = drop_duplicate_33(df_campo)
            df_ciudad.rename(columns={"circuitop": "circuito"}, inplace=True)
            df_campo.rename(columns={"circuito33": "circuito"}, inplace=True)
            df_final: pd.DataFrame = (
                df_ciudad.copy()
                if df_campo.empty
                else df_campo.copy()
                if df_ciudad.empty
                else pd.concat([df_ciudad, df_campo])
            )
            df_final["id"] = np.arange(df_final.shape[0]) + 1
        else:
            df_final = pd.DataFrame(
                {
                    "id": 0,
                    "circuito33": 0,
                    "bloque": 0,
                    "circuitop": 0,
                    "clientes": 0,
                    "fecharetiro": None,
                    "fechacierre": None,
                    "mwafectados": 0,
                    "idapagon": 0,
                    "mwafectados_xc": 0,
                    "mwafectados_xc_hs": 0,
                    "conteo_cto": 0,
                    "tiempo": 0,
                    "total_tiempo": 0,
                    "total_mw_xb": 0,
                    "total_mw_xc_xb": 0,
                    "mwt": 0,
                    "mwt_xc": 0,
                    "mwt_xc_hs": 0,
                },
                index=[0],
            )

        data = {
            "actual": df_final.fillna("").to_dict(orient="records"),
            "cli_apag": df_final["clientes"].sum(),
            "cli_apab": qs[1]["cli_apab"],
            "cir_apab": qs[1]["cant"],
            "cli_noapab": qs[2]["cli_noapab"],
            "cir_noapab": qs[2]["cant"],
            "cir_apag": df_final["id"].max(),
            "curvat_ha": qs[3]["curvat_ha"],
            "curvat_hs": qs[3]["curvat_hs"],
        }

        return Response(data)


class ActualmunListAPIView(ListAPIView):
    queryset = VActualmunapagon.objects.all()
    serializer_class = ApActualmunListSerializer


class ApApagadosListAPIView(ListAPIView):
    def get_queryset(self):
        fecha = self.request.query_params["fecha"]
        fecha_i = dt.datetime.strptime(fecha, "%Y-%m-%d").date()
        fechai = timezone.datetime.combine(fecha_i, dt.time.min).replace(
            tzinfo=timezone.utc
        )
        fechaf = timezone.datetime.combine(fecha_i, dt.time.max).replace(
            tzinfo=timezone.utc
        )
        return ApApagon.deficit.lista_apagados(fechai, fechaf)

    def list(self, request, *args, **kwargs):
        havana_tz = zoneinfo.ZoneInfo("America/Havana")
        fecha = (
            timezone.localtime(timezone.now())
            .astimezone(havana_tz)
            .replace(tzinfo=None)
        )

        df = pd.DataFrame(self.get_queryset())
        df = df.rename(
            columns={
                "idcircuitop__circuito33": "circuito33",
                "idcircuitop__bloque": "bloque",
                "idcircuitop__circuitop": "circuitop",
                "idcircuitop__clientes": "clientes",
                "idcircuitop__zonaafectada": "zonaafectada",
            }
        )
        try:
            fechactual = pd.to_datetime(fecha, format="%Y-%m-%d %H:%M")
            df["fecharetiro"] = pd.to_datetime(
                df["fecharetiro"].dt.tz_convert(None), format="%Y-%m-%d %H:%M"
            )

            conteo_cto = df.groupby("circuitop")["circuitop"].count()
            df["vecesa"] = df["circuitop"].map(conteo_cto)

            mask_abtos = df["fechacierre"].isnull()
            dfa = df.loc[mask_abtos]
            dfc = df.loc[~mask_abtos]
            dfc.loc[:, ("tiempo",)] = 0
            dfa.loc[:, ("tiempo",)] = 0

            if dfa.shape[0] > 0:
                dfa.loc[:, ("tiempo",)] = (
                    fechactual - dfa["fecharetiro"]
                ) // pd.Timedelta(minutes=1)

            if dfc.shape[0] > 0:
                dfc.loc[:, ("fechacierre",)] = pd.to_datetime(
                    dfc["fechacierre"], format="%Y-%m-%d %H:%M", errors="coerce"
                ).dt.tz_convert(None)
                dfc.loc[:, ("tiempo",)] = (
                    dfc["fechacierre"] - dfc["fecharetiro"]
                ) // pd.Timedelta(minutes=1)
            df = pd.concat([dfa, dfc])
            suma_tiempo = df.groupby("circuitop")["tiempo"].sum()
            df["tiempo_total"] = df["circuitop"].map(suma_tiempo)
            df["mwafectados"] = pd.to_numeric(df["mwafectados"])
            df["id"] = np.arange(df.shape[0]) + 1
            data = {
                "listado": df.sort_values(["fecharetiro", "circuitop"]).to_dict(
                    orient="records"
                )
            }
            return Response(data)
        except KeyError:
            return Response("No existen afectaciones por déficit de feneración")


class UltaperListAPIView(ListAPIView):
    queryset = VUltaperapagon.objects.all()
    serializer_class = ApUltaperListSerializer


@api_view(["GET"])
def ap_curvas(request):
    apagable = request.query_params.get("apagable")
    qs = VCurvaapagon.objects.exclude(idcircuitop=136)
    if apagable not in [None, ""]:
        apagable_bool = apagable.lower() in ["true", "1", "yes"]
        qs = qs.filter(apagable=apagable_bool)
    sub_total = qs.aggregate(
        h0=Sum("h0"),
        h1=Sum("h1"),
        h2=Sum("h2"),
        h3=Sum("h3"),
        h4=Sum("h4"),
        h5=Sum("h5"),
        h6=Sum("h6"),
        h7=Sum("h7"),
        h8=Sum("h8"),
        h9=Sum("h9"),
        h10=Sum("h10"),
        h11=Sum("h11"),
        h12=Sum("h12"),
        h13=Sum("h13"),
        h14=Sum("h14"),
        h15=Sum("h15"),
        h16=Sum("h16"),
        h17=Sum("h17"),
        h18=Sum("h18"),
        h19=Sum("h19"),
        h20=Sum("h20"),
        h21=Sum("h21"),
        h22=Sum("h22"),
        h23=Sum("h23"),
    )
    data = qs.values()
    return Response({"data": data, "sub_total": sub_total})


@api_view()
def ult_apert(request):
    havana_tz = pytz.timezone("America/Havana")
    fecha = (
        timezone.localtime(timezone.now()).astimezone(havana_tz).replace(tzinfo=None)
    )
    hora = str(fecha.astimezone(havana_tz).hour)
    qs_campo = VUltaperapagon.con_servicio.campo(hora).values(
        "bloque",
        "circuito33",
        "circuitop",
        "mw_xc",
        "tiempoua",
        "minutos",
        "fechacierre",
        "codigosub",
    )

    qs_ciudad = (
        VUltaperapagon.con_servicio.ciudad(hora)
        .values(
            "bloque",
            "circuito33",
            "circuitop",
            "mw_xc",
            "tiempoua",
            "minutos",
            "fechacierre",
            "codigosub",
        )
        .order_by("-minutos")
    )

    sum_mw_ca = qs_campo.aggregate(sum_mw_ca=Sum("mw_xc", default=0))["sum_mw_ca"]
    sum_mw_ci = qs_ciudad.aggregate(sum_mw_ci=Sum("mw_xc", default=0))["sum_mw_ci"]

    df_campo = pd.DataFrame(qs_campo)
    if len(df_campo) > 0:
        choises = [
            df_campo["circuitop"],
            df_campo["circuitop"],
            df_campo["circuitop"],
            df_campo["circuitop"],
            df_campo["circuitop"],
            df_campo["circuitop"],
        ]
        conditions = [
            df_campo["circuitop"] == "Sola   D409",
            df_campo["circuitop"] == "Minas 1   M562",
            df_campo["circuitop"] == "Senado  D404",
            df_campo["circuitop"] == "Imias Y545",
            df_campo["circuitop"] == "La Jagua  D1069",
            df_campo["circuitop"] == "Ignacio Y-349",
        ]

        df_campo.loc[:, ("circuito33",)] = np.select(
            conditions, choises, df_campo["circuito33"]
        )

        suma_mw = df_campo.groupby("circuito33")["mw_xc"].sum()
        df_campo["carga"] = df_campo["circuito33"].map(suma_mw)
        df_campo = df_campo.sort_values("minutos", ascending=False).drop_duplicates(
            "circuito33"
        )
        df_campo["fechacierre"] = pd.to_datetime(
            df_campo["fechacierre"].dt.tz_convert(None), format="%Y-%m-%d %H:%M"
        )

        df_campo["id"] = np.arange(df_campo.shape[0]) + 1

    df_ciudad = pd.DataFrame(qs_ciudad)
    if len(df_ciudad) > 0:
        df_ciudad["fechacierre"] = pd.to_datetime(
            df_ciudad["fechacierre"].dt.tz_convert(None), format="%Y-%m-%d %H:%M"
        )
        df_ciudad["id"] = np.arange(df_ciudad.shape[0]) + 1

    data = {
        "campo": df_campo.to_dict(orient="records"),
        "ciudad": df_ciudad.to_dict(orient="records"),
        "sum_mw_ca": sum_mw_ca,
        "sum_mw_ci": sum_mw_ci,
    }
    return Response(data=data)


@api_view()
def est_turnos(request):
    fechai = request.query_params.get("fechai", str(dt.datetime.now().date()))
    fecha = fechai.split("-")
    fecha_i = "-".join(fecha[::-1])
    query: str = sqlalchemy.text("exec sp_Web_ListarApagonTurnos33kv @FechaI=:fecha_i")
    df = pd.read_sql_query(sql=query, con=conn(), params={"fecha_i": fecha_i})
    mask_ciudad = df["Circuito33"] == ""
    df_ciudad = df.loc[mask_ciudad]
    df_campo = df.loc[~mask_ciudad][
        ["Bloque", "Circuito33", "CircuitoP", "T01", "T02", "T03", "T04"]
    ]

    choises = [
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
    ]
    conditions = [
        df_campo["CircuitoP"] == "Sola   D409",
        df_campo["CircuitoP"] == "Minas 1   M562",
        df_campo["CircuitoP"] == "Senado  D404",
        df_campo["CircuitoP"] == "Imias Y545",
        df_campo["CircuitoP"] == "La Jagua  D1069",
        df_campo["CircuitoP"] == "Ignacio Y-349",
    ]

    df_campo.loc[:, ("Circuito33",)] = np.select(
        conditions, choises, df_campo["Circuito33"]
    )

    df_campo = df_campo.sort_values("T01", ascending=False).drop_duplicates(
        "Circuito33"
    )

    results = {
        "campo": df_campo[
            ["Bloque", "Circuito33", "CircuitoP", "T01", "T02", "T03", "T04"]
        ].to_dict("records"),
        "ciudad": df_ciudad[
            ["Bloque", "CircuitoP", "T01", "T02", "T03", "T04"]
        ].to_dict("records"),
    }
    return Response(results)


@api_view()
def est_horarios(request):
    fechai = request.query_params.get("fechai", str(dt.datetime.now().date()))
    fecha = fechai.split("-")
    fecha_i = "-".join(fecha[::-1])
    query: str = sqlalchemy.text("exec sp_Web_ListarApagonHorarios @FechaI=:fecha_i")
    df = pd.read_sql_query(sql=query, con=conn(), params={"fecha_i": fecha_i})
    mask_ciudad = df["Circuito33"] == ""
    df_ciudad = df.loc[mask_ciudad]
    df_campo = df.loc[~mask_ciudad][
        [
            "Bloque",
            "Circuito33",
            "CircuitoP",
            "T01",
            "T02",
            "T03",
            "T04",
            "T05",
            "T06",
            "T07",
            "T0T",
        ]
    ]

    choises = [
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
        df_campo["CircuitoP"],
    ]
    conditions = [
        df_campo["CircuitoP"] == "Sola   D409",
        df_campo["CircuitoP"] == "Minas 1   M562",
        df_campo["CircuitoP"] == "Senado  D404",
        df_campo["CircuitoP"] == "Imias Y545",
        df_campo["CircuitoP"] == "La Jagua  D1069",
        df_campo["CircuitoP"] == "Ignacio Y-349",
    ]

    df_campo.loc[:, ("Circuito33",)] = np.select(
        conditions, choises, df_campo["Circuito33"]
    )

    df_campo = df_campo.sort_values("Circuito33", ascending=False).drop_duplicates(
        "Circuito33"
    )

    results = {
        "campo": df_campo[
            [
                "Bloque",
                "Circuito33",
                "T01",
                "T02",
                "T03",
                "T04",
                "T05",
                "T06",
                "T07",
                "T0T",
            ]
        ].to_dict("records"),
        "ciudad": df_ciudad[
            [
                "Bloque",
                "CircuitoP",
                "T01",
                "T02",
                "T03",
                "T04",
                "T05",
                "T06",
                "T07",
                "T0T",
            ]
        ].to_dict("records"),
    }
    return Response(results)


@api_view()
def cargaretirada(request):
    fechai = request.query_params.get("fechai", str(dt.datetime.now().date()))
    fecha = fechai.split("-")
    fecha_i = "-".join(fecha[::-1])
    query1: str = sqlalchemy.text("exec sp_Web_ListarApagonCargaRet @FechaI=:fecha_i")
    query2: str = sqlalchemy.text(
        "exec sp_Web_ListarApagonCargaRetDAF @FechaI=:fecha_i"
    )
    df1 = pd.read_sql_query(sql=query1, con=conn(), params={"fecha_i": fecha_i})
    df2 = pd.read_sql_query(sql=query2, con=conn(), params={"fecha_i": fecha_i})

    data = {
        "cargaret": df1.to_dict(orient="records"),
        "daf": df2.to_dict(orient="records"),
    }
    return Response(data)


@login_required()
def ahora_switching(request):
    # nombre = request.GET.get("nombre", "")
    now = dt.datetime.now()
    hora_actual = now.hour
    hora_siguiente = (now + dt.timedelta(hours=1)).hour

    df = ApApagon.deficit.ahora_switching()
    mw_abiertos = df[f"h{hora_actual}"].sum()
    mw_abiertos_hs = df[f"h{hora_siguiente}"].sum()
    df["mw_ahora"] = df[f"h{hora_actual}"]
    df["mw_hora_sig"] = df[f"h{hora_siguiente}"]

    # df = df.query(f"Nombre.str.contains('{nombre}', case=False)", engine="python")
    df["tiempo"] = (
        (dt.datetime.now() - df["Abierto"]).dt.total_seconds().div(60).astype(int)
    )
    df["tiempouc"] = (
        (df["Abierto"] - df["UltimaFechaCierre"]).dt.total_seconds().div(60).astype(int)
    )
    df.drop_duplicates("Nombre", keep="last", inplace=True)
    df.sort_values("Abierto", inplace=True)
    df["Nrow"] = range(1, len(df) + 1)
    df = df.loc[
        :,
        [
            "Nrow",
            "Nombre",
            "Desconectivo",
            "Abierto",
            "MW",
            "mw_ahora",
            "mw_hora_sig",
            "tiempo",
            "tiempouc",
        ],
    ]
    return JsonResponse(
        {
            "lista": df.to_dict(orient="records"),
            "mw_abiertos": mw_abiertos,
            "mw_abiertos_hs": mw_abiertos_hs,
            "hora_siguiente": hora_siguiente,
            # "nombre": nombre,
        },
        safe=False,
    )


@login_required()
def ahora_switching_cerrados(request):
    # nombre = request.GET.get("nombre", "")
    now = dt.datetime.now()
    hora_actual = now.hour
    hora_siguiente = (now + dt.timedelta(hours=1)).hour

    qsv = VCurvaapagon.curvas.v_cargaapagon()
    dfc = pd.DataFrame(qsv)
    df = ApApagon.deficit.ahora_switching_cerrados()
    mw_totales = dfc[f"h{hora_actual}"].sum()
    mw_totales_hs = dfc[f"h{hora_siguiente}"].sum()
    df["mw_ahora"] = df[f"h{hora_actual}"]
    df["mw_hora_sig"] = df[f"h{hora_siguiente}"]
    df.drop_duplicates("Desconectivo", keep="last", inplace=True)
    y316_exists = df["Desconectivo"].eq("Y316").any()

    if not y316_exists:
        df = df[df["Desconectivo"] != "Y102"]
    else:
        y316_row = df[df["Desconectivo"] == "Y316"].iloc[0]
        hora_316 = y316_row["Abierto"]
        hora_316c = y316_row["Cerrado"]

        y102_mask = df["Desconectivo"] == "Y102"
        df.loc[y102_mask, "Abierto"] = hora_316
        df.loc[y102_mask, "Cerrado"] = hora_316c

    if "Y-283" in df["Nombre"].values:
        hora_283 = df.loc[df["Nombre"] == "Y-283", "Abierto"].iloc[0]
        df.loc[df["Nombre"] == "Y-410", "Abierto"] = hora_283

    df["tiempo"] = (
        (dt.datetime.now() - df["Cerrado"]).dt.total_seconds().div(60).astype(int)
    )
    df["tiempoua"] = (
        (df["Cerrado"] - df["Abierto"]).dt.total_seconds().div(60).astype(int)
    )
    # df.drop_duplicates('Nombre', keep='last', inplace=True)

    df = df.loc[
        :,
        [
            "Nombre",
            "Desconectivo",
            "Cerrado",
            "mw_ahora",
            "mw_hora_sig",
            "tiempo",
            "tiempoua",
        ],
    ]
    return JsonResponse(
        {
            "lista": df.to_dict(orient="records"),
            "mw_totales": mw_totales,
            "mw_totales_hs": mw_totales_hs,
        },
        safe=False,
    )


@login_required()
def tiempo_abto_cerrado(request):
    p_fechai = request.GET.get("fechai", "2025-07-01")
    p_fechaf = request.GET.get("fechaf", "2025-07-01")
    fechai = dt.datetime.strptime(p_fechai, "%Y-%m-%d").date()
    fechaf = dt.datetime.strptime(p_fechaf, "%Y-%m-%d").date()
    df = ApApagon.deficit.tiempos_abto_cerrado(fechai, fechaf)
    return JsonResponse({"lista": df.to_dict(orient="records")})


@login_required()
def estadisticas_tiempos_sw(request):
    fechai = request.GET.get("fechai")
    fechaf = request.GET.get("fechaf")
    fechai = dt.datetime.strptime(fechai, "%Y-%m-%d").date()
    fechaf = dt.datetime.strptime(fechaf, "%Y-%m-%d").date()
    dias = (fechaf - fechai).days + 1
    ahora = dt.datetime.now()

    df = ApApagon.deficit.estadisticas_tiempos_sw(fechai, fechaf, dias)

    if fechai != ahora.date():
        minutosdia = 1440 * dias
    else:
        minutosdia = ahora.hour * 60 + ahora.minute

    def min_to_hhmm(minutos):
        return f"{int(minutos // 60):02d}:{int(minutos % 60):02d}"

    df["TpoServido"] = minutosdia - df["TpoTotalM"]

    mediana = min_to_hhmm(df["TpoTotalM"].median())

    return JsonResponse(
        {"lista": df.to_dict(orient="records"), "dias": dias, "mediana": mediana},
        safe=True,
    )
