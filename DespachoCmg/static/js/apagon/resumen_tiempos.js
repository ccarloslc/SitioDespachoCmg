import {DtEsLanguage, DTpaginacion} from "../modulos.js";

const d = document,
    $table1 = d.querySelector("#resumen-tiempos");
let datatable,
    dataTableIsInit = false;

DTpaginacion(6)
localStorage.setItem('fecha_get', moment().format('Y-MM-DD HH:mm'));

function setdtsearch() {
$('#resumen-tiempos tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});
}
window.initDatatableRt = async () => {
    if (dataTableIsInit) {
        datatable.destroy();

    }
    setdtsearch();
    datatable = $('#resumen-tiempos').DataTable({
        pageLength: 25,
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        order: [[7, 'asc']],
        buttons: [
            {
                extend: 'copy',
                text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'excel', className: 'btn-sm btn-lime',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Carga Retirada - ${fecha}>`
                }
            },
            {
                extend: 'print',
                title: function () {

                    return `<span style="position: relative; top: -200px; left:12%">UEB DESPACHO <br>
                            <small>Circunvalación Norte Km 4 1/2, Ciudad Camagüey, Cuba</small></span><br>
                            <span style="position: relative;top:-130px;left:74%"><small>Fecha reporte: <u>${localStorage.getItem('fecha_get')}</u></small></span><br>
                            <span style="position: relative;top:-100px;left:5%">Tiempo Abierto | Cerrado</span>`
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
                        .removeClass("table-responsive-sm")
                        .removeClass("table-responsive-md")
                    ;
                }
            }
        ],
        initComplete: function () {
            // Apply the search
            this.api().columns().every(function () {
                    let that = this;

                    $('input', this.footer()).on('input', function (ev) {
                        if (this.value.length === 0) {
                            that.search(this.value).draw();
                        }
                    });

                    $('input', this.footer()).on('keyup', function (ev) {
                        if (ev.keyCode === 13 || this.value.length >= 3) {
                            that.search(this.value).draw();
                        }
                    });
                });
        },
        language: DtEsLanguage,
    });
    dataTableIsInit = true;
}

$table1.classList.add("table-responsive-sm", "table-responsive-md")
document.addEventListener("DOMContentLoaded", () => {
    initDatatableRt();
    $table1.classList.add("table-responsive-sm", "table-responsive-md")
});