import {DtEsLanguage} from "../modulos.js";

$.fn.DataTable.ext.pager.numbers_length = 5;
moment.locale('es');

function format_fecha(fecha, locale = "es-MX", tz = "UTC") {
    return new Date(fecha).toLocaleString(locale, {timeZone: tz})
}

document.addEventListener("DOMContentLoaded", () => {

    $('#data-table-actualmun tfoot th.dtsearch').each(function () {
        let title = $(this).text();
        $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
    });

    let tabla = $("#data-table-actualmun").DataTable({
        processing: true,
        serverSide: true,
        contentType: "application/json",
        ajax: "/apagon/actualmun/api/?format=datatables",
        columnDefs: [
            {"className": "text-center", "targets": [0,2]},
            {"orderable": false,"targets": [0]},
        ],
        bPaginate:false,
        columns: [
            // {'data': 'idea'},
            {'data': 'idprov',
            render :(nTd, sData, oData,meta) => {
                 return meta.row + meta.settings._iDisplayStart + 1;
                }


            },
            {'data': 'nombre'},
            {'data': 'mwtotal'},
        ],
        // responsive: true,
        order: [[0, 'des']],
        rowGroup: {
            startRender: null,
            endRender: function (rows, group) {
                // let salaryAvg = rows
                //     .data()
                //     .pluck(5)
                //     .reduce(function (a, b) {
                //         return a + b.replace(/[^\d]/g, '') * 1;
                //     }, 0) / rows.count();
                // salaryAvg = $.fn.dataTable.render.number(',', '.', 0, '$').display(salaryAvg);
                let listSum, suma, columna;
                columna = "mwtotal"
                listSum = []
                suma = rows
                    .data()
                    .pluck(columna)
                    .reduce(function (a, b) {
                        return a + b * 1;
                    }, 0);
                listSum.push(suma)

                if (group === 'CAM') {
                    group = 'OBE Prov Camagüey'
                }
                return $('<tr/>')
                    .append('<td colspan="2"><span class="semi-bold">Carga apagada en MW de la : ' + group + '</span></td>')
                    .append('<td class="text-center text-inverse"><h6>' + listSum[0].toFixed(2) + '</h6></td>')
                // .append('<td/>');
                // .append('<td>' + salaryAvg + '</td>');
            },
            dataSrc: function (row) {
                return row.idprov;
            }
        },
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
        },
        // autoWidth:true,
        language: DtEsLanguage
    });
})
;