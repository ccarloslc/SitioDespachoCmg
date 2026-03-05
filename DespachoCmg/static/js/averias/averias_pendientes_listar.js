function datos_averias_pendientes_listar(usuario_id) {

    $("#data-table-averias-pendientes").DataTable({
        'serverSide': true,
        'ajax': '/api/averias_p/?format=datatables',
        'columns': [
            {
                'data': 'folio', "fnCreatedCell": function (nTd, sData, oData, iRow, iCol) {
                    $(nTd).html("<a onclick='detalle_moddal(tecnicos/averia/detalle/)" + oData.folio + "'" +
                        "class='btn btn-outline-primary btn-circle btn-xs'>" + oData.folio + "</a>");
                }
            },
            {'data': 'lugar.nombre'},
            {'data': 'fechatg'},
            {'data': 'recepcionadopor.username'},
            {'data': 'informadapor'},
            {'data': 'informadoa'},
            {'data': 'descripcion'},
            {
                'data': null, "fnCreatedCell": function (nTd, sData, oData, iRow, iCol) {
                    $(nTd).html("<a href='/tecnicos/averias_solucionar/" + oData.folio + "' " +
                        "class='btn btn-sm btn-outline-danger width-90 m-r-0'>Solucionar</a>");
                }
            }
        ],
        // "aoColumnDefs": [
        //     {
        //         "aTargets": [7],
        //         "mData": "folio",
        //         "mRender": function (data, type, full) {
        //             return '<a href="/tecnicos/averias_solucionar/' + data.folio + '" ' +
        //                 'class="btn btn-outline-danger width-100 btn-block m-auto">Editar</a>';
        //         }
        //     }
        // ],
        'responsive': true,
        // 'searching': false,
        'lengthChange': false,
        // 'paginate': false,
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