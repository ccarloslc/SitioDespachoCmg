import {DtEsLanguage, DTpaginacion} from '../modulos.js';

const d = document,
    $table = d.querySelector("#tabla-aplistado"),
    $tbody1 = $table.querySelector('tbody'),
    $template = d.getElementById("template-aplistado").content,
    $panel = d.querySelector(".panel"),
    $panelbody = d.querySelector(".panel-body"),
    $div = d.createElement("div"),
    $span = d.createElement("span"),
    $fragment = d.createDocumentFragment(),
    $form = d.querySelector('#formulario');

function convertDateFormat(string) {
    return string.split('/').reverse().join('-');
}

$('#tabla-aplistado tfoot th.dtsearch').each(function () {
    let title = $(this).text();
    $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
});
DTpaginacion(6)
let dataTable;
let dataTableIsInit = false;
const initDatatable = async (fecha) => {
    if (dataTableIsInit) {
        dataTable.destroy();
        $tbody1.innerHTML = "";
    }
    await listaMediciones(fecha);
    dataTable = $('#tabla-aplistado').DataTable({
        "language": DtEsLanguage,
        columnDefs: [
            {
                "aTargets": [9],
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
                "mData": "timepo_total",
                "mRender": (nTd, sData, oData, iRow, iCol) => {
                    let dia = Math.floor((oData.timepo_total) / 1440),
                        hora = (Math.floor(((oData.timepo_total) % 1440) / 60)) >= 10 ? (Math.floor(((oData.timepo_total) % 1440) / 60)) : "0" + (Math.floor(((oData.timepo_total) % 1440) / 60)),
                        minuto = ((oData.timepo_total) % 60) >= 10 ? (oData.timepo_total) % 60 : "0" + (oData.timepo_total) % 60;
                    return `${dia}, ${hora}:${minuto}`;
                }
            },
            {"orderable": false, "targets": [11]},
        ],
        // columnDefs: [
        //     // {"className": "text-center", "targets": [0, 1, 2, 5, 6, 7, 8, 9]},
        //     {"orderable": false, "targets": [11]},
        // ],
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
    dataTableIsInit = true;
}

const listaMediciones = async (fecha = "") => {
    try {
        const response = await fetch(`/apagon/listado/api/?fecha=${fecha}`),
            data = await response.json();
        data.listado.forEach(el => {
            $template.querySelector(".id").textContent = el.id;
            $template.querySelector(".bloque").textContent = (el.bloque);
            $template.querySelector(".circuito33").textContent = (el.circuito33) === "" || (el.circuitop) === "C31" ? "Ciudad" : el.circuito33;
            $template.querySelector(".circuitop").textContent = (el.circuitop);
            $template.querySelector(".fecharetiro").textContent = moment(el.fecharetiro).format('Y-M-D HH:mm');
            $template.querySelector(".fechacierre").innerHTML = el.fechacierre === "NaT" ? "<span class='badge badge-info'>ABIERTO</span>" : moment(el.fechacierre).format('Y-M-D HH:mm');
            $template.querySelector(".clientes").textContent = (el.clientes);
            $template.querySelector(".mwafectados").textContent = (el.mwafectados).toFixed(2);
            $template.querySelector(".vecesa").textContent = (el.vecesa);
            $template.querySelector(".tiempo").textContent = (el.tiempo);
            $template.querySelector(".tiempo-total").textContent = (el.tiempo_total);
            $template.querySelector(".zona-afectada").textContent = (el.zonaafectada);
            let $clone = d.importNode($template, true);
            $fragment.appendChild($clone);
        });
        $table.querySelector("tbody").appendChild($fragment);
        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div)
    } catch (ex) {
        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div)
    }

};
$form.addEventListener('submit', async ev => {
    ev.preventDefault();
    const fecha = ev.target.fecha.value,
        fechai = convertDateFormat(fecha);
    $panel.classList.add('panel-loading');
    $div.classList.add('panel-loader');
    $span.classList.add('spinner-small');
    $div.appendChild($span);
    $panelbody.appendChild($div);
    $form.setAttribute('method', 'GET');

    await initDatatable(fechai);

});

d.addEventListener('DOMContentLoaded', () => {
    $panel.classList.add('panel-loading');
    $div.classList.add('panel-loader');
    $span.classList.add('spinner-small');
    $div.appendChild($span);
    $panelbody.appendChild($div);
    let fecha = moment().format('Y-M-D');
    initDatatable(fecha)
});

