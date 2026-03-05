import {DtEsLanguage} from "../modulos.js";


const d = document,
    $table1 = d.querySelector("#est-horarios-ciudad"),
    $table2 = d.querySelector("#est-horarios-campo");

$.fn.DataTable.ext.pager.numbers_length = 6;
let dataTable1, dataTable2, dataTableIsInit = false;

$('#est-horarios-ciudad tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});
$('#est-horarios-campo tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});


    dataTable1 = $('#est-horarios-ciudad').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-11 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
                columnDefs: [
            {
                "aTargets": [2],
                "mData": "T01",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T01) / 1440),
                        hora = (Math.floor(((oData.T01) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T01) % 1440) / 60)) : "0" + (Math.floor(((oData.T01) % 1440) / 60)),
                        minuto = ((oData.T01) % 60) >= 10 ? (oData.T01) % 60 : "0" + (oData.T01) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                    {
                "aTargets": [3],
                "mData": "T02",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T02) / 1440),
                        hora = (Math.floor(((oData.T02) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T02) % 1440) / 60)) : "0" + (Math.floor(((oData.T02) % 1440) / 60)),
                        minuto = ((oData.T02) % 60) >= 10 ? (oData.T02) % 60 : "0" + (oData.T02) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [4],
                "mData": "T03",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T03) / 1440),
                        hora = (Math.floor(((oData.T03) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T03) % 1440) / 60)) : "0" + (Math.floor(((oData.T03) % 1440) / 60)),
                        minuto = ((oData.T03) % 60) >= 10 ? (oData.T03) % 60 : "0" + (oData.T03) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [5],
                "mData": "T04",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T04) / 1440),
                        hora = (Math.floor(((oData.T04) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T04) % 1440) / 60)) : "0" + (Math.floor(((oData.T04) % 1440) / 60)),
                        minuto = ((oData.T04) % 60) >= 10 ? (oData.T04) % 60 : "0" + (oData.T04) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [6],
                "mData": "T05",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T05) / 1440),
                        hora = (Math.floor(((oData.T05) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T05) % 1440) / 60)) : "0" + (Math.floor(((oData.T05) % 1440) / 60)),
                        minuto = ((oData.T05) % 60) >= 10 ? (oData.T05) % 60 : "0" + (oData.T05) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [7],
                "mData": "T06",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T06) / 1440),
                        hora = (Math.floor(((oData.T06) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T06) % 1440) / 60)) : "0" + (Math.floor(((oData.T06) % 1440) / 60)),
                        minuto = ((oData.T06) % 60) >= 10 ? (oData.T06) % 60 : "0" + (oData.T06) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [8],
                "mData": "T07",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T07) / 1440),
                        hora = (Math.floor(((oData.T07) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T07) % 1440) / 60)) : "0" + (Math.floor(((oData.T07) % 1440) / 60)),
                        minuto = ((oData.T07) % 60) >= 10 ? (oData.T07) % 60 : "0" + (oData.T07) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [9],
                "mData": "T0T",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T0T) / 1440),
                        hora = (Math.floor(((oData.T0T) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T0T) % 1440) / 60)) : "0" + (Math.floor(((oData.T0T) % 1440) / 60)),
                        minuto = ((oData.T0T) % 60) >= 10 ? (oData.T0T) % 60 : "0" + (oData.T0T) % 60;
                    return `${hora}:${minuto}`;
                }
            },

        ],



        buttons: [
            {extend: 'copy',
                text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'excel', className: 'btn-sm btn-lime',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Horarios - Ciudad - ${fecha}>`
                }
            },
            {
                extend: 'pdf', className: 'btn-sm btn-danger',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Horarios - Ciudad - ${fecha}>`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Horarios - Ciudad - <small>actualizado ${fecha} </small>`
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
        // responsive: true,
        order:[4],
        language: DtEsLanguage,
        initComplete: function () {
            // Apply the search
            this.api()
                .columns()
                .every(function () {
                    var that = this;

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
        }
    });
    $table1.classList.add("table-responsive")

    dataTable2 = $('#est-horarios-campo').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-11 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
                                     columnDefs: [
            {
                "aTargets": [2],
                "mData": "T01",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T01) / 1440),
                        hora = (Math.floor(((oData.T01) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T01) % 1440) / 60)) : "0" + (Math.floor(((oData.T01) % 1440) / 60)),
                        minuto = ((oData.T01) % 60) >= 10 ? (oData.T01) % 60 : "0" + (oData.T01) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                    {
                "aTargets": [3],
                "mData": "T02",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T02) / 1440),
                        hora = (Math.floor(((oData.T02) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T02) % 1440) / 60)) : "0" + (Math.floor(((oData.T02) % 1440) / 60)),
                        minuto = ((oData.T02) % 60) >= 10 ? (oData.T02) % 60 : "0" + (oData.T02) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [4],
                "mData": "T03",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T03) / 1440),
                        hora = (Math.floor(((oData.T03) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T03) % 1440) / 60)) : "0" + (Math.floor(((oData.T03) % 1440) / 60)),
                        minuto = ((oData.T03) % 60) >= 10 ? (oData.T03) % 60 : "0" + (oData.T03) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [5],
                "mData": "T04",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T04) / 1440),
                        hora = (Math.floor(((oData.T04) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T04) % 1440) / 60)) : "0" + (Math.floor(((oData.T04) % 1440) / 60)),
                        minuto = ((oData.T04) % 60) >= 10 ? (oData.T04) % 60 : "0" + (oData.T04) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [6],
                "mData": "T05",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T05) / 1440),
                        hora = (Math.floor(((oData.T05) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T05) % 1440) / 60)) : "0" + (Math.floor(((oData.T05) % 1440) / 60)),
                        minuto = ((oData.T05) % 60) >= 10 ? (oData.T05) % 60 : "0" + (oData.T05) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [7],
                "mData": "T06",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T06) / 1440),
                        hora = (Math.floor(((oData.T06) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T06) % 1440) / 60)) : "0" + (Math.floor(((oData.T06) % 1440) / 60)),
                        minuto = ((oData.T06) % 60) >= 10 ? (oData.T06) % 60 : "0" + (oData.T06) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [8],
                "mData": "T07",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T07) / 1440),
                        hora = (Math.floor(((oData.T07) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T07) % 1440) / 60)) : "0" + (Math.floor(((oData.T07) % 1440) / 60)),
                        minuto = ((oData.T07) % 60) >= 10 ? (oData.T07) % 60 : "0" + (oData.T07) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [9],
                "mData": "T0T",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.T0T) / 1440),
                        hora = (Math.floor(((oData.T0T) % 1440) / 60)) >= 10 ? (Math.floor(((oData.T0T) % 1440) / 60)) : "0" + (Math.floor(((oData.T0T) % 1440) / 60)),
                        minuto = ((oData.T0T) % 60) >= 10 ? (oData.T0T) % 60 : "0" + (oData.T0T) % 60;
                    return `${hora}:${minuto}`;
                }
            },

        ],
        buttons: [
            {extend: 'copy',
            text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'excel', className: 'btn-sm btn-lime',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Horarios - Campo - ${fecha}>`
                }
            },
            {
                extend: 'pdf', className: 'btn-sm btn-danger',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Horarios - Campo - ${fecha}>`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Horarios - Campo | <small>actualizado: ${fecha}</small>`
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
        order:[1],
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

    })
    ;
    $table2.classList.add("table-responsive")









