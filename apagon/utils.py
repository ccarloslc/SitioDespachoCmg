import datetime as dt
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

file_data = "/etc/config.json"

load_dotenv()


# def get_config(arch):
#     with open(arch, "r") as config_file:
#         config = json.load(config_file)
#     return config
#
#
# param = get_config(file_data)


def conn(
    # username=os.getenv("DATABASE_USER"),
    # password=os.getenv("DATABASE_PASSWORD"),
    # server_name=os.getenv("DATABASE_HOST"),
    # database_name=os.getenv("DATABASE_NAME1"),
):
    connection_string = f"mssql+pyodbc://{os.getenv('DATABASE_USER')}:{os.getenv('DATABASE_PASSWORD')}@{os.getenv('DATABASE_HOST')}/{os.getenv('DATABASE_NAME1')}?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes"
    engine = create_engine(connection_string)
    return engine


def drop_duplicate_33(df: pd.DataFrame):
    choises = [
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
    ]
    conditions = [
        df["circuitop"] == "Sola   D409",
        df["circuitop"] == "Minas 1   M562",
        df["circuitop"] == "Senado  D404",
        df["circuitop"] == "Imias Y545",
        df["circuitop"] == "La Jagua  D1069",
        df["circuitop"] == "Ignacio Y-349",
    ]

    df.loc[:, ("circuito33",)] = np.select(conditions, choises, df["circuito33"])
    suma_mw = df.groupby("circuito33")["mwafectados"].sum()
    suma_mwxc = df.groupby("circuito33")["mwafectados_xc"].sum()
    suma_mwxchs = df.groupby("circuito33")["mwafectados_xc_hs"].sum()
    df.loc[:, "mwafectados"] = df["circuito33"].map(suma_mw)
    df.loc[:, "mwafectados_xc"] = df["circuito33"].map(suma_mwxc)
    df.loc[:, "mwafectados_xc_hs"] = df["circuito33"].map(suma_mwxchs)
    df: pd.DataFrame = df.drop_duplicates("circuito33")
    df.loc[:, "circuitop"] = df["circuitop"].apply(
        lambda cp: cp
        if cp == "Sola   D409"
        or cp == "Minas 1   M562"
        or cp == "Senado  D404"
        or cp == "Imias Y545"
        or cp == "La Jagua  D1069"
        or cp == "Ignacio Y-349"
        else "...."
    )
    return df


def eliminar_duplicados_33(df: pd.DataFrame):
    choises = [
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
        df["circuitop"],
    ]
    conditions = [
        df["circuitop"] == "Sola   D409",
        df["circuitop"] == "Minas 1   M562",
        df["circuitop"] == "Senado  D404",
        df["circuitop"] == "Imias Y545",
        df["circuitop"] == "La Jagua  D1069",
        df["circuitop"] == "Ignacio Y-349",
    ]

    df.loc[:, ("circuito33",)] = np.select(conditions, choises, df["circuito33"])
    df: pd.DataFrame = df.drop_duplicates("circuito33")
    df.loc[:, "circuitop"] = df["circuitop"].apply(
        lambda cp: cp
        if cp == "Sola   D409"
        or cp == "Minas 1   M562"
        or cp == "Senado  D404"
        or cp == "Imias Y545"
        or cp == "La Jagua  D1069"
        or cp == "Ignacio Y-349"
        else "...."
    )
    return df


def split_daterange(
    rfecha: str = f"{str(dt.datetime.now().date())} -- {str(dt.datetime.now().date())}",
):
    rango_fecha = rfecha.split(" -- ")
    fechai, fechaf = rango_fecha
    fechai = fechai.split("-")
    fechaf = fechaf.split("-")
    return fechai, fechaf
