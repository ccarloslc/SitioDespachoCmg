# import datetime as dt
from django import forms
from tecnicos.models import Diario, Lugares, Averias, Equipo, AveriasSolucionadas, AveriasCanceladas
import pytz
from datetime import (timedelta as td, datetime as dt)


class DiarioForm(forms.ModelForm):
    fechatg = forms.DateTimeField(label='',
                                  widget=forms.TextInput(
                                      attrs={'id': 'fecha',
                                             'type': 'text',
                                             'class': 'form-control',
                                             'name': 'fecha'}), error_messages={'messages': u'Fecha no aceptada'
                                                                                })
    observacion = forms.CharField(label='',
                                  widget=forms.Textarea(
                                      attrs={'class': 'form-control',
                                             'id': 'observacion',
                                             'cols': 30, 'rows': 5,
                                             'placeholder': 'Observaciones',
                                             'name': 'obs'}))

    class Meta:
        model = Diario
        fields = [
            'observacion',
            'fechatg',
            'usuario'
        ]

    def clean_observacion(self, *arg, **kwargs):
        observacion = self.cleaned_data.get('observacion')
        if observacion != '':
            return observacion
        else:
            raise forms.ValidationError('El contenido no puede estar en blanco')

    def clean_fechatg(self, *arg, **kwargs):
        fechatg = self.cleaned_data.get('fechatg')
        if fechatg < dt.now(tz=pytz.timezone('America/New_York')):
            print(fechatg + td(hours=1))
            return fechatg

        else:
            raise forms.ValidationError('*')


class AveriasForm(forms.ModelForm):
    fechatg = forms.DateTimeField(label='Fecha:',
                                  widget=forms.TextInput(
                                      attrs={'id': 'fecha',
                                             'type': 'text',
                                             'class': 'form-control',
                                             'name': 'fecha'}), error_messages={'messages': u'Fecha no aceptada'
                                                                                })

    informadapor = forms.CharField(label='',
                                   widget=forms.TextInput(
                                       attrs={'class': 'form-control',
                                              'id': 'informadapor',
                                              'type': 'text',
                                              'name': 'informadapor',
                                              'placeholder': 'Informado por'}))

    informadoa = forms.CharField(label='Informado a:',
                                 required=False,
                                 widget=forms.TextInput(
                                     attrs={'class': 'form-control',
                                            'id': 'informadoa',
                                            'type': 'text',
                                            'name': 'informadoa',
                                              'placeholder': 'Informado a'}))

    descripcion = forms.CharField(label='',
                                  widget=forms.Textarea(
                                      attrs={'class': 'form-control',
                                             'id': 'observacion',
                                             'cols': 30, 'rows': 4,
                                             'placeholder': 'Observaciones',
                                             'name': 'obs'}))

    lugar = forms.ModelChoiceField(label='',
                                   widget=forms.Select(
                                       attrs={'class': 'combobox',
                                              'id': 'lugar',
                                              'name': 'lugar'}),
                                   queryset=Lugares.objects.all().order_by('nombre'))

    equipo = forms.ModelChoiceField(label='',
                                    widget=forms.Select(
                                        attrs={'class': 'combobox',
                                               'id': 'equipo',
                                               'name': 'equipo'}),
                                    queryset=Equipo.objects.all())

    class Meta:
        model = Averias
        fields = [
            'descripcion',
            'fechatg',
            'recepcionadopor',
            'informadapor',
            'informadoa',
            'lugar',
            'equipo',
            'estado',
        ]

    def clean_fechatg(self, *arg, **kwargs):
        fechatg = self.cleaned_data.get('fechatg')
        if fechatg < dt.now(tz=pytz.timezone('America/New_York')):
            return fechatg
        else:
            raise forms.ValidationError('*')

    def clean_estado(self, *arg, **kwargs):
        estado = self.cleaned_data.get('estado')
        if estado is not None:
            return estado
        else:
            raise forms.ValidationError('*')


class AveriasSolucionarForm(forms.ModelForm):
    atendidapor = forms.CharField(label='Atendida por:',
                                  required=False,
                                  widget=forms.TextInput(
                                      attrs={'class': 'form-control col-lg-12 m-b-15',
                                             'id': 'atendidapor',
                                             'type': 'text',
                                             'name': 'atendidapor'}))

    fechasolucion = forms.DateTimeField(label='Fecha:',
                                        widget=forms.TextInput(
                                            attrs={'id': 'fecha',
                                                   'type': 'text',
                                                   'class': 'form-control m-l-10',
                                                   'name': 'fecha'}), error_messages={'messages': u'Fecha no aceptada'})

    trabajo = forms.CharField(label='',
                              widget=forms.Textarea(
                                  attrs={'class': 'form-control col-md-12 m-b-15',
                                         'id': 'trabajo',
                                         'cols': 30, 'rows': 5,
                                         'placeholder': 'trabajo',
                                         'name': 'obs'}))

    class Meta:
        model = AveriasSolucionadas
        fields = [
            'folio',
            'tecnicoguar',
            'atendidapor',
            'fechasolucion',
            'trabajo',
        ]

    def clean_fechasolucion(self, *arg, **kwargs):
        fechasolucion = self.cleaned_data.get('fechasolucion')
        if fechasolucion < dt.now(tz=pytz.timezone('America/Havana')):
            return fechasolucion
        else:
            raise forms.ValidationError('No valida')


class AveriasCancelarForm(forms.ModelForm):
    fechatg = forms.DateTimeField(label='Fecha:',
                                  widget=forms.TextInput(
                                      attrs={'id': 'fecha',
                                             'type': 'text',
                                             'class': 'form-control m-l-10',
                                             'name': 'fecha'}), error_messages={'messages': u'Fecha no aceptada'})

    candeladapor = forms.CharField(label='',
                                   widget=forms.TextInput(
                                       attrs={'class': 'form-control col-lg-12 m-b-15',
                                              'id': 'informadapor',
                                              'type': 'text',
                                              'name': 'informadapor'}))

    observaciones = forms.CharField(label='',
                                    widget=forms.Textarea(
                                        attrs={'class': 'form-control col-md-12 m-b-15',
                                               'id': 'observaciones',
                                               'cols': 30, 'rows': 5,
                                               'placeholder': 'Observaciones',
                                               'name': 'observaciones'}))

    class Meta:
        model = AveriasCanceladas
        fields = [
            'folio',
            'fechatg',
            'tecnicoguar',
            'candeladapor',
            'observaciones',
        ]

    def clean_fechatg(self, *arg, **kwargs):
        fechatg = self.cleaned_data.get('fechatg')
        if fechatg < dt.now(tz=pytz.timezone('America/Havana')):
            return fechatg
        else:
            raise forms.ValidationError('*')

    # def clean_folio(self,folio):
    #     folioa=Averias.objects.get(folio=folio)
    #     if folioa is not None:
    #         folio=AveriasCanceladas(folio=folioa)
    #     else:
    #         raise forms.ValidationError('Sin folio')

    # def clean_tecnicoguar(self):
    #     pass
