import {DtEsLanguage} from "../modulos.js";

document.addEventListener("DOMContentLoaded", () => {

    $('#data-table-carga tfoot th.dtsearch').each(function () {
        let title = $(this).text();
        $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
    });

    let tabla = $("#data-table-carga").DataTable({
        processing: true,
        serverSide: true,
        contentType: "application/json",
        ajax: "/apagon/carga/api/?format=datatables",
        "columnDefs": [
            {"className": "text-center", "targets": [0]}
        ],
        columns: [
            {'data': 'bloque'},
            {'data': 'h0'},
            {'data': 'h1'},
            {'data': 'h2'},
            {'data': 'h3'},
            {'data': 'h4'},
            {'data': 'h5'},
            {'data': 'h6'},
            {'data': 'h7'},
            {'data': 'h8'},
            {'data': 'h9'},
            {'data': 'h10'},
            {'data': 'h11'},
            {'data': 'h12'},
            {'data': 'h13'},
            {'data': 'h14'},
            {'data': 'h15'},
            {'data': 'h16'},
            {'data': 'h17'},
            {'data': 'h18'},
            {'data': 'h19'},
            {'data': 'h20'},
            {'data': 'h21'},
            {'data': 'h22'},
            {'data': 'h23'},

        ],
        // responsive: true,
        // displayLength: 27,
        order: [[0, 'asc']],
        // autoWidth:true,
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        buttons: [
            {extend: 'copy',
            text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'excel', className: 'btn-sm btn-lime',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Cargas por Hora - ${fecha}`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Cargas por Hora | <small>actualizado: ${fecha}</small>`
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
        paging: false
    });
})
;