document.addEventListener("DOMContentLoaded", () => {
    moment.locale('es');

    function tiempo(fechai, fechaf) {
        let fecha1 = moment(fechai);
        let fecha2 = moment(fechaf);
        let diferenciaf = fecha1.diff(fecha2, 'minutes',);
        return moment.duration(diferenciaf, 'minutes',).humanize()
    }

    document.addEventListener("click", (ev) => {
        if (!ev.target.matches("td a")) return false
        localStorage.setItem("wpAveriaFolio", ev.target.dataset.folio)
    })
    $('#data-table-av-solucionadas tfoot th.dtsearch').each(function () {
        let title = $(this).text();
        $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
    });    
    let $table = $("#data-table-av-solucionadas").DataTable({
        'serverSide': true,
        'ajax': '/api/averias_s/?format=datatables',
        'columns': [
            {
              'data': "folio.folio",
              render: function (nTd, sData, oData) {
                return `<a href="/tecnicos/averia/solucionada/detalle" 
                class="btn btn-outline-success btn-circle btn-xs" 
                data-folio="${oData.folio.folio}">${oData.folio.folio}</a>`;
                }
            },
            {'data': 'folio.lugar.nombre'},
            {'data': 'folio.fechatg'},
            {'data': 'fechasolucion'},
            {
              'data': null,
              render: function (nTd, sData, oData) {
                return tiempo(oData.fechasolucion, oData.folio.fechatg)
              }
            },
            {'data': 'trabajo'},
        ],
        'responsive': true,
        initComplete: function () {
            // Apply the search
            this.api()
                .columns()
                .every(function () {
                    var that = this;

                    $('input', this.footer()).on('keyup', function (ev) {
                        if (ev.keyCode === 13) {
                            that.search(this.value).draw();
                        }
                    });
                });
        },
        'order': [[2, "desc"]],
        "language": {
            "decimal": "",
            "emptyTable": "No hay información para mostrar",
            "info": "Mostrando _START_ a _END_ de _TOTAL_ Entradas",
            "infoEmpty": "Mostrando 0 de 0 Entradas",
            "infoFiltered": "(Filtrado de un total de _MAX_ entradas)",
            "infoPostFix": "",
            "thousands": "",
            "lengthMenu": "Mostrar _MENU_ Entradas",
            "loadingRecords": "Cargando...",
            "processing": "Procesando...",
            "search": "Buscar:",
            "zeroRecords": "No se encontró resultado",
            "paginate": {
                "first": "Primero",
                "last": "Último",
                "next": "Siguiente",
                "previous": "Anterior",
            },
        }
    });
    let $globalSearch = $("#data-table-av-solucionadas").DataTable();
    $("#globalSearch").keyup(function () {
        $globalSearch.search($(this).val()).draw();
    });
})

