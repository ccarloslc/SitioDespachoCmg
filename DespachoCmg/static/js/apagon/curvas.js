import {DtEsLanguage, DTpaginacion} from "../modulos.js";

const d = document,
    $table1 = d.querySelector("#data-table-curvas"),
    $tablesttd = d.querySelectorAll("#table-subtotales tbody tr td"),
    $tbody1 = $table1.querySelector('tbody'),
    $template1 = d.getElementById("template1").content,
    $panelbody = d.querySelector(".panel-body"),
    $div = d.createElement("div"),
    $span = d.createElement("span"),
    $fragment1 = d.createDocumentFragment(),
    $perr = d.querySelector("#perr"),
    $panelreload = d.querySelector(['.panel-reload']),
    $rbtodos = d.getElementById(['rbtodos']),
    $rbapagables = d.getElementById(['rbapagables']),
    $rbnoapagables = d.getElementById(['rbnoapagables']);

$('#data-table-curvas tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});

DTpaginacion(6)
let dataTable,
    dataTableIsInit = false;


function convertDateFormat(string) {
    return string.split('/').reverse().join('-');
}


const initDatatable = async (apagables="") => {
    if (dataTableIsInit) {
        dataTable.destroy();
        $tbody1.innerHTML = "";


    }
    await listaActual(apagables);
    dataTable = $('#data-table-curvas').DataTable({
        pageLength: 25,
		order: [[1, 'asc']],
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
                    return `Curvas de Carga - ${fecha}`
                }
            },
            {
                extend: 'print',
                title: function () {
                    let fecha = moment().format('Y-MM-DD HH:mm')
                    return `Curvas de Carga | <small>actualizado: ${fecha}</small>`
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
        rowGroup: {
            startRender: null,
            endRender: function (rows, group) {
                let listSum, suma, columna;
                columna = ["4", "5", "6","7","8","9","10","11","12","13",
                    "14","15","16","17","18","19","20","21","22","23","24","25","26","27"]
                listSum = []
                for (let i = 0; i <= columna.length; i++) {
                    suma = rows
                        .data()
                        .pluck(columna[i])
                        .reduce(function (a, b) {
                            return a + b * 1;
                        }, 0);
                    listSum.push(suma)
                }
                if (group === '') {
                    group = 'Camagüey'
                }
                return $('<tr/>')
                    .append('<td colspan="4"><span class="semi-bold">MW pertenecientes a Bloque ' + group + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[0].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[1].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[2].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[3].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[4].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[5].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[6].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[7].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[8].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[9].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[10].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[11].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[12].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[13].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[14].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[15].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[16].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[17].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[18].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[19].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[20].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[21].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[22].toFixed(2) + '</span></td>')
                    .append('<td><span class="semi-bold">' + listSum[23].toFixed(2) + '</span></td>');
                // .append('<td/>');
                // .append('<td>' + salaryAvg + '</td>');
            },
            dataSrc: function (row) {
                return row["1"];
            }
        },
        initComplete: function () {
            // Apply the search
            this.api()
                .columns()
                .every(function () {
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
    });
    dataTableIsInit = true;
}

const listaActual = async (apagable="") => {
    // $panel.classList.add('panel-loading');
    $div.classList.add("panel-loader");
    $span.classList.add("spinner-small");
    $div.appendChild($span);
    // $panelbody.appendChild($div);
    try {
        const res = await fetch(`/apagon/curvas/api/?apagable=${apagable}`),
            data = await res.json();
        if (!res.ok) throw {status: res.status, statusText: res.statusText};
        moment.locale('es');
        Object.entries(data.sub_total).forEach(([hora, valor], index) => {
            $tablesttd[index].innerText=valor;
        });
        data.data.forEach(el => {
            // $template1.querySelector(".id").textContent = el.id;
            $template1.querySelector(".bloque").textContent = el.bloque;
            $template1.querySelector(".circuito33").textContent = el.circuito33;
            $template1.querySelector(".circuitop").textContent = el.circuitop;
            $template1.querySelector(".h00").textContent = (el.h0).toFixed(2);
            $template1.querySelector(".h01").textContent = (el.h1).toFixed(2);
            $template1.querySelector(".h02").textContent = (el.h2).toFixed(2);
            $template1.querySelector(".h03").textContent = (el.h3).toFixed(2);
            $template1.querySelector(".h04").textContent = (el.h4).toFixed(2);
            $template1.querySelector(".h05").textContent = (el.h5).toFixed(2);
            $template1.querySelector(".h6").textContent = (el.h6).toFixed(2);
            $template1.querySelector(".h7").textContent = (el.h7).toFixed(2);
            $template1.querySelector(".h8").textContent = (el.h8).toFixed(2);
            $template1.querySelector(".h9").textContent = (el.h9).toFixed(2);
            $template1.querySelector(".h10").textContent = (el.h10).toFixed(2);
            $template1.querySelector(".h11").textContent = (el.h11).toFixed(2);
            $template1.querySelector(".h12").textContent = (el.h12).toFixed(2);
            $template1.querySelector(".h13").textContent = (el.h13).toFixed(2);
            $template1.querySelector(".h14").textContent = (el.h14).toFixed(2);
            $template1.querySelector(".h15").textContent = (el.h15).toFixed(2);
            $template1.querySelector(".h16").textContent = (el.h16).toFixed(2);
            $template1.querySelector(".h17").textContent = (el.h17).toFixed(2);
            $template1.querySelector(".h18").textContent = (el.h18).toFixed(2);
            $template1.querySelector(".h19").textContent = (el.h19).toFixed(2);
            $template1.querySelector(".h20").textContent = (el.h20).toFixed(2);
            $template1.querySelector(".h21").textContent = (el.h21).toFixed(2);
            $template1.querySelector(".h22").textContent = (el.h22).toFixed(2);
            $template1.querySelector(".h23").textContent = (el.h23).toFixed(2);


            let $clone = d.importNode($template1, true);
            $fragment1.appendChild($clone);
        });
        $table1.querySelector("tbody").appendChild($fragment1);

        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div)
    } catch (ex) {
        let message = ex.statusText || "Ocurrió un error";
        // $panel.classList.remove('panel-loading');
        // $panelbody.removeChild($div);

        setTimeout(() => {
            $perr.classList.add("d-none")
        }, 3000);
    }

};

d.addEventListener("DOMContentLoaded", ()=>{initDatatable()});
$rbtodos.addEventListener('click',()=>{initDatatable($rbtodos.value)})
$rbapagables.addEventListener('click', ()=>{initDatatable($rbapagables.value)})
$rbnoapagables.addEventListener('click',()=>{initDatatable($rbnoapagables.value)})
$panelreload.addEventListener("click", async () => {
    await initDatatable();
});








