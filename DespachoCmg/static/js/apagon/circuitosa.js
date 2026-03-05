import {DtEsLanguage} from "../modulos.js";

document.addEventListener("DOMContentLoaded", () => {
    $.fn.DataTable.ext.pager.numbers_length = 5;
    $('#data-table-circuitosa tfoot th.dtsearch').each(function () {
        let title = $(this).text();
        $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
    });

    let tabla = $("#data-table-circuitosa").DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        buttons: [
            {
                extend: 'copy',
                text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'print',

                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `<span style="position: relative; top: -200px; left:12%">UEB DESPACHO <br>
<small>Circunvalación Norte Km 4 1/2, Ciudad Camagüey, Cuba</small></span><br>
<span style="position: relative;top:-130px;left:74%"><small>Fecha reporte: <u>${localStorage.getItem('fecha_get')}</u></small></span><br>
<span style="position: relative;top:-100px;left:5%">Circuitos Apagables y No Apagables</span>`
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
        processing: true,
        serverSide: true,
        contentType: "application/json",
        ajax: "/apagon/circuitosA/api/?format=datatables",
        columns: [
            {'data': 'bloque'},
            {'data': 'municipio'},
            {
                'data': 'circuito33',
                render: (nTd, sData, oData) => {
                    return oData.circuito33 ? oData.circuito33 : 'Camagüey'
                }
            },
            {'data': 'circuitop'},
            {'data': 'zona'},
            {'data': 'clientes'},
            {
                'data': 'apagable',
                render: (nTd, sData, oData) => {
                    return oData.apagable === true ? "Si" : 'No'
                }
            },


        ],
        responsive: true,
        // displayLength: 27,
        "lengthMenu": [[150, 100, 50, 25],[150, 100, 50, 25]],
        "pageLength": 150,
        order: [[2, 'asc']],
        "language": DtEsLanguage,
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
        },
        // autoWidth:true,

    });
})
;