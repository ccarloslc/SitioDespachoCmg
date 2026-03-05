import {DtEsLanguage} from "../modulos.js";

const d = document,
    $table1 = d.querySelector("#table-ciudad"),
    $table2 = d.querySelector("#table-campo"),
    $tbody1 = $table1.querySelector('tbody'),
    $tbody2 = $table2.querySelector('tbody'),
    $template1 = d.getElementById("template-ciudad").content,
    $template2 = d.getElementById("template-campo").content,
    $panel = d.querySelectorAll(".panel"),
    $panelbody = d.querySelectorAll(".panel-body"),
    $div = d.createElement("div"),
    $span = d.createElement("span"),
    $fragment1 = d.createDocumentFragment(),
    $fragment2 = d.createDocumentFragment(),
    $panelreload = d.querySelectorAll('.panel-reload'),
	$sum_mw_ca = d.querySelector('#sum_mw_ca'),
    $sum_mw_ci = d.querySelector('#sum_mw_ci');

$.fn.DataTable.ext.pager.numbers_length = 6;
let dataTable1, dataTable2, dataTableIsInit = false;

$('#table-ciudad tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});
$('#table-campo tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});

function formatFecha(minutos = 0) {
    let dia = Math.floor((minutos) / 1440),
        hora = (Math.floor(((minutos) % 1440) / 60)) >= 10 ? (Math.floor(((minutos) % 1440) / 60)) : "0" + (Math.floor(((minutos) % 1440) / 60)),
        minuto = ((minutos) % 60) >= 10 ? (minutos) % 60 : "0" + (minutos) % 60;
    return `${dia}, ${hora}:${minuto}`;
}


const initDatatable = async () => {
    if (dataTableIsInit) {
        dataTable1.destroy();
        dataTable2.destroy();
        $tbody1.innerHTML = "";
        $table1.classList.remove("table-responsive")
        $tbody2.innerHTML = "";
        $table2.classList.remove("table-responsive")
    }
    await ctos_conservicio();

    dataTable1 = $('#table-ciudad').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        buttons: [
            {extend: 'copy',
                text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'excel', className: 'btn-sm btn-lime',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Circuitos del Ciudad Con Servicio - ${fecha}>`
                }
            },
            // {
            //     extend: 'pdf', className: 'btn-sm btn-danger',
            //     title: function () {
            //         let fecha = moment().format('Y-MM-DD HH:mm')
            //         return `Circuitos del Ciudad Con Servicio - ${fecha}>`
            //     }
            // },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Circuitos del Ciudad Con Servicio - <small>actualizado ${fecha} </small>`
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

    dataTable2 = $('#table-campo').DataTable({
        dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
        buttons: [
            {extend: 'copy',
            text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
            },
            {
                extend: 'excel', className: 'btn-sm btn-lime',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Circuitos del Campo Con Servicio - ${fecha}>`
                }
            },
            {
                extend: 'pdf', className: 'btn-sm btn-danger',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Circuitos del Campo Con Servicio - ${fecha}>`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Circuitos del Campo Con Servicio | <small>actualizado: ${fecha}</small>`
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

    })
    ;
    $table2.classList.add("table-responsive")

    dataTableIsInit = true;
}

const ctos_conservicio = async () => {
    $panel[0].classList.add('panel-loading');
    $div.classList.add("panel-loader");
    $span.classList.add("spinner-small");
    $div.appendChild($span);
    $panelbody[0].appendChild($div);
    try {
        const res = await fetch('/apagon/ultaper/api'),
            data = await res.json();
        if (!res.ok) throw {status: res.status, statusText: res.statusText};
        moment.locale('es');
		$sum_mw_ca.textContent = data.sum_mw_ca;
        $sum_mw_ci.textContent = data.sum_mw_ci;
        data.ciudad.forEach(el => {
            $template1.querySelector(".id").textContent = el.id;
            $template1.querySelector(".bloque").textContent = (el.bloque);
            $template1.querySelector(".codigosub").textContent = (el.codigosub);
            $template1.querySelector(".circuitop").textContent = (el.circuitop);
            $template1.querySelector(".fecha").textContent = moment(el.fechacierre).format('Y-MM-DD HH:mm');
            $template1.querySelector(".tiempo").textContent = formatFecha(el.minutos);
            $template1.querySelector(".tiempoua").textContent = formatFecha(el.tiempoua);
            $template1.querySelector(".carga").textContent = el.mw_xc;
            let $clone = d.importNode($template1, true);
            $fragment1.appendChild($clone);
        });
        $table1.querySelector("tbody").appendChild($fragment1);
        $panel[0].classList.remove('panel-loading');
        $panelbody[0].removeChild($div)

        data.campo.forEach(el => {
            $template2.querySelector(".id").textContent = el.id;
            $template2.querySelector(".bloque").textContent = (el.bloque);
            $template2.querySelector(".codigosub").textContent = (el.codigosub);
            $template2.querySelector(".circuito33").textContent = (el.circuito33);
            $template2.querySelector(".fecha").textContent = moment(el.fechacierre).format('Y-MM-DD HH:mm');
            $template2.querySelector(".tiempo").textContent = formatFecha(el.minutos);
            $template2.querySelector(".tiempoua").textContent = formatFecha(el.tiempoua);
            $template2.querySelector(".carga").textContent = el.carga;
            let $clone2 = d.importNode($template2, true);
            $fragment2.appendChild($clone2);
        });
        $table2.querySelector("tbody").appendChild($fragment2);
    } catch (ex) {
        let message = ex.statusText || "Ocurrió un error";
        console.log(message)
    }

};

$panelreload[0].addEventListener("click", initDatatable);
$panelreload[1].addEventListener("click", initDatatable);
d.addEventListener("DOMContentLoaded", initDatatable)








