function cargarDatos(usuario_id, grupo) {

    $("#data-table-av-canceladas").DataTable({
        'serverSide': true,
        'ajax': '/api/averias_c/?format=datatables',
        'columns': [
            {'data': 'folio.folio'},
            {'data': 'folio.fechatg'},
            {'data': 'fechatg'},
            {'data': 'observaciones'},
        ],
        'responsive': true,
        // 'searching': false,
        // 'lengthChange': false,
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
}