document.addEventListener("DOMContentLoaded", () => {
    moment.locale('es');

    document.addEventListener("click", (ev) => {
        if (!ev.target.matches("td a")) return false
        localStorage.setItem("wpAveriaFolio", ev.target.dataset.folio)
    });
    
    $('#data-table-av-pendientes .dtsearch').each(function () {
        let title = $(this).text();
        $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
    });
    
    let table = $("#data-table-av-pendientes").DataTable({
        'processing': true,
        'serverSide': true,
        'ajax': '/api/averias_p/?format=datatables',
        'columns': [
            {
              'data': 'folio',
              render: function (nTd, sData, oData) {
                    return `<a href="/tecnicos/averia/detalle"
                    class="btn btn-outline-danger btn-circle btn-xs"
                    data-folio="${oData.folio}">${oData.folio}</a>`;
              }
            },
            {'data': 'fechatg'},
            {'data': 'lugar.nombre'},
            {'data': 'equipo.nombre'},
            {'data': 'descripcion'},
            {
              'data': null,
                render: function (nTd, sData, oData) {
                    if (grupo.includes("Administradores") || (grupo.includes("Tecnicos"))) {
                        return `<a href="/tecnicos/averias_solucionar/${oData.folio}"
                            class="btn btn-sm btn-outline-danger width-90 m-r-0">Solucionar</a>`;
                    } else {
                        return `<a href="/tecnicos/averias_solucionar/${oData.folio}"
                            class="btn btn-sm btn-outline-danger width-90 m-r-0 disabled">Solucionar</a>`;
                    }
                }
            },
        ],
        responsive: true,
        "columnDefs": [{
            "targets": [4, 5],
            "searchable": false,
            }
        ],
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
            "buttons": {
                "copy": "Copiar",
                "print": "Inprimir",
            }
        }
    });
    
    let $globalSearch = $("#data-table-av-pendientes").DataTable();
    $("#globalSearch").keyup(function () {
        $globalSearch.search($(this).val()).draw();
    });

})