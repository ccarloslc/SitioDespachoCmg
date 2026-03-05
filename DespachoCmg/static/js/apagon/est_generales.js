import {DtEsLanguage} from "../modulos.js";

// $('#func-linea-sw').DataTable({
//     language: DtEsLanguage,
//     responsive: true,
// })
//
// $('#func-linea').DataTable({
//     language: DtEsLanguage,
//     responsive: true,
// })


const d = document,
    $table1 = d.querySelector("#est-generales-ciudad"),
    $table2 = d.querySelector("#est-generales-campo"),

    $tbody1 = $table1.querySelector('tbody'),
    $tbody2 = $table2.querySelector('tbody');

$.fn.DataTable.ext.pager.numbers_length = 6;
let dataTable1, dataTable2, dataTableIsInit = false;

$('#est-generales-ciudad tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});
$('#est-generales-campo tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});


    dataTable1 = $('#est-generales-ciudad').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-11 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
                columnDefs: [
                    {
                "aTargets": [3],
                "mData": "TpoTotalM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoTotalM) / 1440),
                        hora = (Math.floor(((oData.TpoTotalM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoTotalM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoTotalM) % 1440) / 60)),
                        minuto = ((oData.TpoTotalM) % 60) >= 10 ? (oData.TpoTotalM) % 60 : "0" + (oData.TpoTotalM) % 60;
                    return `${dia}, ${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [4],
                "mData": "TpoTotalDM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoTotalDM) / 1440),
                        hora = (Math.floor(((oData.TpoTotalDM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoTotalDM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoTotalDM) % 1440) / 60)),
                        minuto = ((oData.TpoTotalDM) % 60) >= 10 ? (oData.TpoTotalDM) % 60 : "0" + (oData.TpoTotalDM) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [5],
                "mData": "TpoMaxM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoMaxM) / 1440),
                        hora = (Math.floor(((oData.TpoMaxM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoMaxM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoMaxM) % 1440) / 60)),
                        minuto = ((oData.TpoMaxM) % 60) >= 10 ? (oData.TpoMaxM) % 60 : "0" + (oData.TpoMaxM) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [6],
                "mData": "TpoMinM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoMinM) / 1440),
                        hora = (Math.floor(((oData.TpoMinM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoMinM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoMinM) % 1440) / 60)),
                        minuto = ((oData.TpoMinM) % 60) >= 10 ? (oData.TpoMinM) % 60 : "0" + (oData.TpoMinM) % 60;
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
                    return `Apagón por Turnos - Ciudad - ${fecha}>`
                }
            },
            {
                extend: 'pdf', className: 'btn-sm btn-danger',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Turnos - Ciudad - ${fecha}>`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Turnos - Ciudad - <small>actualizado ${fecha} </small>`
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

    dataTable2 = $('#est-generales-campo').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-11 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        columnDefs: [
                    {
                "aTargets": [3],
                "mData": "TpoTotalM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoTotalM) / 1440),
                        hora = (Math.floor(((oData.TpoTotalM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoTotalM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoTotalM) % 1440) / 60)),
                        minuto = ((oData.TpoTotalM) % 60) >= 10 ? (oData.TpoTotalM) % 60 : "0" + (oData.TpoTotalM) % 60;
                    return `${dia}, ${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [4],
                "mData": "TpoTotalDM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoTotalDM) / 1440),
                        hora = (Math.floor(((oData.TpoTotalDM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoTotalDM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoTotalDM) % 1440) / 60)),
                        minuto = ((oData.TpoTotalDM) % 60) >= 10 ? (oData.TpoTotalDM) % 60 : "0" + (oData.TpoTotalDM) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                {
                "aTargets": [5],
                "mData": "TpoMaxM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoMaxM) / 1440),
                        hora = (Math.floor(((oData.TpoMaxM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoMaxM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoMaxM) % 1440) / 60)),
                        minuto = ((oData.TpoMaxM) % 60) >= 10 ? (oData.TpoMaxM) % 60 : "0" + (oData.TpoMaxM) % 60;
                    return `${hora}:${minuto}`;
                }
            },
                                                    {
                "aTargets": [6],
                "mData": "TpoMinM",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.TpoMinM) / 1440),
                        hora = (Math.floor(((oData.TpoMinM) % 1440) / 60)) >= 10 ? (Math.floor(((oData.TpoMinM) % 1440) / 60)) : "0" + (Math.floor(((oData.TpoMinM) % 1440) / 60)),
                        minuto = ((oData.TpoMinM) % 60) >= 10 ? (oData.TpoMinM) % 60 : "0" + (oData.TpoMinM) % 60;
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
                    return `Apagón por Turnos - Campo - ${fecha}>`
                }
            },
            {
                extend: 'pdf', className: 'btn-sm btn-danger',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Turnos - Campo - ${fecha}>`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Apagón por Turnos - Campo | <small>actualizado: ${fecha}</small>`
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

// const ctos_conservicio = async () => {
//     $panel[0].classList.add('panel-loading');
//     $div.classList.add("panel-loader");
//     $span.classList.add("spinner-small");
//     $div.appendChild($span);
//     $panelbody[0].appendChild($div);
//     try {
//         const res = await fetch('/apagon/ultaper/api'),
//             data = await res.json();
//         if (!res.ok) throw {status: res.status, statusText: res.statusText};
//         moment.locale('es');
//
//         data.ciudad.forEach(el => {
//             $template1.querySelector(".id").textContent = el.id;
//             $template1.querySelector(".bloque").textContent = (el.bloque);
//             $template1.querySelector(".codigosub").textContent = (el.codigosub);
//             $template1.querySelector(".circuitop").textContent = (el.circuitop);
//             $template1.querySelector(".fecha").textContent = moment(el.fechacierre).format('Y-MM-DD HH:mm');
//             $template1.querySelector(".tiempo").textContent = formatFecha(el.minutos);
//             $template1.querySelector(".carga").textContent = el.mw_xc;
//             let $clone = d.importNode($template1, true);
//             $fragment1.appendChild($clone);
//         });
//         $table1.querySelector("tbody").appendChild($fragment1);
//         $panel[0].classList.remove('panel-loading');
//         $panelbody[0].removeChild($div)
//
//         data.campo.forEach(el => {
//             $template2.querySelector(".id").textContent = el.id;
//             $template2.querySelector(".bloque").textContent = (el.bloque);
//             $template2.querySelector(".codigosub").textContent = (el.codigosub);
//             $template2.querySelector(".circuito33").textContent = (el.circuito33);
//             $template2.querySelector(".fecha").textContent = moment(el.fechacierre).format('Y-MM-DD HH:mm');
//             $template2.querySelector(".tiempo").textContent = formatFecha(el.minutos);
//             $template2.querySelector(".carga").textContent = el.carga;
//             let $clone2 = d.importNode($template2, true);
//             $fragment2.appendChild($clone2);
//         });
//         $table2.querySelector("tbody").appendChild($fragment2);
//     } catch (ex) {
//         let message = ex.statusText || "Ocurrió un error";
//         console.log(message)
//     }
//
// };

// $panelreload[0].addEventListener("click", initDatatable);
// $panelreload[1].addEventListener("click", initDatatable);
// d.addEventListener("DOMContentLoaded", initDatatable)








