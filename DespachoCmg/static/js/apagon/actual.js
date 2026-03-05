import {DtEsLanguage, DTpaginacion} from "../modulos.js";


const d = document, $table1 = d.querySelector(".tabla1"),
    $tbody1 = $table1.querySelector('tbody'),
    $template1 = d.getElementById("crud-template1").content,
    $panel = d.querySelector(".panel"),
    $panelbody = d.querySelector(".panel-body"),
    $div = d.createElement("div"),
    $span = d.createElement("span"),
    $spantitle = d.querySelector('h4 span'),
    $fragment1 = d.createDocumentFragment(),
    $perr = d.querySelector("#perr"),
    $panelreload = d.querySelector(['.panel-reload']),
    $phead1 = d.querySelector(['.MWhs']);


$('#data-table-actual tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});

DTpaginacion(6)
let dataTable,
    dataTableIsInit = false;

const initDatatable = async () => {
    if (dataTableIsInit) {
        dataTable.destroy();
        $tbody1.innerHTML = "";
		$spantitle.innerHTML = "";
    }
    await listaActual();
    let now = moment();
    let hour = now.add('1', 'hours').get('hour');
    $phead1.textContent = "H" + hour;
    dataTable = $('#data-table-actual').DataTable({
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
<span style="position: relative;top:-100px;left:5%">Déficit Actual, ${localStorage.getItem('mwt_imp')} MW</span>`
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
        "aoColumnDefs": [
            {
                "aTargets": [8],
                "mData": "tiempo",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.tiempo) / 1440),
                        hora = (Math.floor(((oData.tiempo) % 1440) / 60)) >= 10 ? (Math.floor(((oData.tiempo) % 1440) / 60)) : "0" + (Math.floor(((oData.tiempo) % 1440) / 60)),
                        minuto = ((oData.tiempo) % 60) >= 10 ? (oData.tiempo) % 60 : "0" + (oData.tiempo) % 60;
                    return `${dia}, ${hora}:${minuto}`;
                }
            },
            {
                "aTargets": [10],
                "mData": "tiempo_total",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.tiempo_total) / 1440),
                        hora = (Math.floor(((oData.tiempo_total) % 1440) / 60)) >= 10 ? (Math.floor(((oData.tiempo_total) % 1440) / 60)) : "0" + (Math.floor(((oData.tiempo_total) % 1440) / 60)),
                        minuto = ((oData.tiempo_total) % 60) >= 10 ? (oData.tiempo_total) % 60 : "0" + (oData.tiempo_total) % 60;
                    return `${dia}, ${hora}:${minuto}`;
                }
            }
        ],
        order: [[1, 'asc']],
        rowGroup: {
            startRender: null,
            endRender: function (rows, group) {
                let listSum, suma, columna;
                columna = ["5", "6", "7"]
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

                return $('<tr/>')
                    .append('<td colspan="5"><span class="semi-bold">Carga apagada en MW del bloque: ' + group + '</span></td>')
                    .append('<td class="text-center text-inverse"><h6>' + listSum[0].toFixed(2) + '</h6></td>')
                    .append('<td class="text-center text-inverse"><h6>' + listSum[1].toFixed(2) + '</h6></td>')
                    .append('<td class="text-center text-inverse"><h6>' + listSum[2].toFixed(2) + '</h6></td>')
                    .append('<td colspan="3"></td>');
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
        }


    });
    dataTableIsInit = true;
}

const listaActual = async () => {
    $panel.classList.add('panel-loading');
    $div.classList.add("panel-loader");
    $span.classList.add("spinner-small");
    $div.appendChild($span);
    $panelbody.appendChild($div);
    try {
        const res = await fetch("/apagon/actual/api"),
            data = await res.json();
        if (!res.ok) throw {status: res.status, statusText: res.statusText};
        moment.locale('es');
        $spantitle.innerHTML = `${(data.actual[0].mwt_xc).toFixed(2)} MW,&nbsp;&nbsp;&nbsp; H${moment().add('1', 'hours').get('hour')}&nbsp;  ${(data.actual[0].mwt_xc_hs).toFixed(2)} MW`;
        localStorage.setItem('mwt_imp', data.actual[0].mwt_xc);
        localStorage.setItem('fecha_get', moment().format('Y-MM-DD HH:mm'));
        data.actual.forEach(el => {
            $template1.querySelector(".id").textContent = el.id;
            $template1.querySelector(".bloque").textContent = el.bloque;
            $template1.querySelector(".circuito33").textContent = el.zona;
            $template1.querySelector(".circuitop").textContent = el.circuito;
            $template1.querySelector(".fecharetiro").textContent = moment(el.fecharetiro).format('Y-M-D HH:mm'); 	
            $template1.querySelector(".mwafectados").textContent = (el.mwafectados).toFixed(2);
            $template1.querySelector(".mwafectados-xc").textContent = (el.mwafectados_xc).toFixed(2);
            $template1.querySelector(".mwafectados-xc-hs").textContent = (el.mwafectados_xc_hs).toFixed(2);
            $template1.querySelector(".tiempo").textContent = el.tiempo;
            $template1.querySelector(".conteo-cto").textContent = el.conteo_cto;
            $template1.querySelector(".total-tiempo").textContent = el.total_tiempo;

            let $clone = d.importNode($template1, true);
            $fragment1.appendChild($clone);
        });
        $table1.querySelector("tbody").appendChild($fragment1);

        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div)
    } catch (ex) {
        let message = ex.statusText || "Ocurrió un error";
        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div);

        $perr.classList.remove("d-none")
        setTimeout(() => {
            $perr.classList.add("d-none")
        }, 3000);
    }

};

d.addEventListener("DOMContentLoaded", initDatatable);
$panelreload.addEventListener("click", () => {
    initDatatable();
});
