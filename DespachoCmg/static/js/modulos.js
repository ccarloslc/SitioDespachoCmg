export function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

export const PI = Math.PI;
export const DtEsLanguage = {
    "decimal": "",
    "emptyTable": "No hay información para mostrar",
    "info": " _START_ a _END_ de _TOTAL_ Entradas",
    "infoEmpty": "Mostrando 0 de 0 Entradas",
    "infoFiltered": "(Filtrado de un total de _MAX_ entradas)",
    "infoPostFix": "",
    "thousands": "",
    "lengthMenu": "Mostrar _MENU_ Entradas",
    "loadingRecords": "Cargando...",
    "Print": "Imprimir",
    "processing": "Procesando...",
    "search": "Buscar:",
    "zeroRecords": "No se encontró resultado",
    "paginate": {
        "first": "Primero",
        "last": "Último",
        "next": ">",
        "previous": "<",
    },
};

export function DTpaginacion(paginas){
    $.fn.DataTable.ext.pager.numbers_length = paginas;
}

export function TiempoTranscurrido(fechacierre) {
    let fechastr=new Date(fechacierre).toLocaleString('en-US', {timeZone:'UTC'})
    let fcierre = new Date(fechastr)
    let fechahoy = new Date()
    let tiempoPasado = fechahoy - fcierre
    let segs = 1000;
    let mins = segs * 60;
    let hours = mins * 60;
    let days = hours * 24;
    let months = days * 30.416666666666668;
    let years = months * 12;
    //calculo
    let anos = Math.floor(tiempoPasado / years);

    tiempoPasado = tiempoPasado - (anos * years);
    let meses = Math.floor(tiempoPasado / months)

    tiempoPasado = tiempoPasado - (meses * months);
    let dias = Math.floor(tiempoPasado / days)

    tiempoPasado = tiempoPasado - (dias * days);
    let horas = Math.floor(tiempoPasado / hours)

    tiempoPasado = tiempoPasado - (horas * hours);
    let minutos = Math.floor(tiempoPasado / mins)


    if (anos === 0 && meses === 0) {
        return 'Han pasado ' + dias + ' dias con ' + horas + ' horas con ' + minutos + ' minutos '
    } else if (anos > 0 && meses === 0) {
        return 'Han pasado ' + anos + ' años con ' + dias + ' dias con ' + horas + ' horas con ' + minutos + ' minutos '
    } else {
        return 'Han pasado ' + anos + ' años con ' + meses + ' meses con ' + dias + ' dias con ' + horas + ' horas con ' + minutos + ' minutos '
    }


    // let numdays = moment(format_fecha(fechacierre), "DD/MM/YYYY, hh:m:s").fromNow();
    // return numdays //+ ":" + numhours + ":" + numminutos;

    //return 'Han pasado ' + dias + ' dias con ' + horas + ' horas con ' + minutos + ' minutos '
}
