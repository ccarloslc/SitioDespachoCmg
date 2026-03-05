import {DtEsLanguage, DTpaginacion} from "../modulos.js";

let dataTable,
    dataTableIsInit = false;

DTpaginacion(6)

localStorage.setItem('fecha_get', moment().format('Y-MM-DD HH:mm'));

window.initDatatable = async () => {
    if (dataTableIsInit) {
        dataTable.destroy();
    }
    dataTable = $('#rot-bloque').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        buttons: [
            {
                extend: 'copy',
                text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'print',
                title: function () {
                    return `<span style="position: relative; top: -200px; left:12%">UEB DESPACHO <br>
<small>Circunvalación Norte Km 4 1/2, Ciudad Camagüey, Cuba</small></span><br>
<span style="position: relative;top:-130px;left:74%"><small>Fecha reporte: <u>${localStorage.getItem('fecha_get')}</u></small></span><br>
<span style="position: relative;top:-100px;left:5%">Bloques de Apagón, ${localStorage.getItem('q_mes')}</span>`
                },
                text: '<i class="glyphicon glyphicon-print"></i><span>Imprimir</span>',
                customize: function (win) {
                    $(win.document.body).addClass('white-bg')
                        .css('font-size', '16px')
                        .prepend('<img alt="Sin Imagen" src="./../../../static/img/headerlogo.png" style="position:relative; top:10px; left:0;" />'
                        );
                    $(win.document.body).find('table')
                        .addClass('compact')
                        .css('font-size', 'inherit')
                        .css('width', '93%')
                        .css('margin-left', '50px')
                        .css('position', 'absolute')
                        .css('top', '285px')
                    ;
                }
            }
        ],
        "language": DtEsLanguage,
        // order: [[1, 'asc']],
    });
    dataTableIsInit = true;
}

document.addEventListener("DOMContentLoaded", () => {
    initDatatable();
    mesanio();
});
