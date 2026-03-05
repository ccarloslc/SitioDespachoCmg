from django import template

register = template.Library()


@register.filter(name="diftiempo")
def diftiempo(minutos: int):
    dia = minutos // 1440
    hora = minutos % 1440
    return f'{dia}:{hora}'


@register.filter(name='tiempo')
def tiempo(value, arg=""):
    """Formatea el tiempo en minutos a dias, horas, minuto"""
    value = str(value)
    dia = int(value) // 1440
    if dia > 1:
        dia = f'{dia} dias'
    else:
        dia = f'{dia} dia'
    hora = int(value) % 1440 // 60
    if hora < 10:
        hora = f'{0}{hora}'
    minuto = int(value) % 60
    if minuto < 10:
        minuto = f'{0}{minuto}'
    return value.replace(value, f'{dia}, {hora}:{minuto}')
