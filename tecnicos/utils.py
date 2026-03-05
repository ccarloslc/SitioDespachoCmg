from datetime import timedelta


def a_minutos(horami, horamf):
    enti, deci = str(horami).split('.')
    entf, decf = str(horamf).split('.')
    tiempo = timedelta(hours=int(entf), minutes=int(decf)) - timedelta(hours=int(enti), minutes=int(deci))
    minutos = int(tiempo.seconds / 60)
    return minutos