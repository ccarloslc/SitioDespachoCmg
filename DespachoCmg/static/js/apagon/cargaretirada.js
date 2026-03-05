import {DtEsLanguage} from "../modulos.js";

const d = document,
    $table1 = d.querySelector("#carga-ret");

$.fn.DataTable.ext.pager.numbers_length = 6;
let dataTable1, dataTable2, dataTableIsInit = false;

$('#carga-ret tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});

dataTable1 = $('#carga-ret').DataTable({
    pageLength: 25,
    dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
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
            extend: 'pdf', className: 'btn-sm btn-danger',
            title: function () {
                let fecha = moment().format('Y-MM-DD HH:mm')
                return `Carga Retirada - ${fecha}>`
            }
        },
        {
            extend: 'print',
            title: function () {
                let fecha = moment().format('Y-MM-DD HH:mm')
                return `Carga Retirada - <small>actualizado ${fecha} </small>`
            },
            text: '<i class="glyphicon glyphicon-print"></i><span>Imprimir</span>',
            customize: function (win) {
                $(win.document.body).addClass('white-bg');
                $(win.document.body).css('font-size', '10px');

                $(win.document.body).find('table')
                    .addClass('compact')
                    .css('font-size', 'inherit');
            }
        }
    ],
    language: DtEsLanguage,
    initComplete: function () {
        // Apply the search
        this.api()
            .columns()
            .every(function () {
                var that = this;

                $('input', this.footer()).on('keyup', function (ev) {
                    if (ev.keyCode === 13 || this.value.length >= 3) {
                        that.search(this.value).draw();
                    }
                });
            });
    }
});
$table1.classList.add("table-responsive-sm", "table-responsive-md")









