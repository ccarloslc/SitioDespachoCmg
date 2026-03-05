function datos_averias_solucionadas_listar(usuario_id) {
    moment.locale('es');
    $("#data-table-averias-solucionadas").DataTable({
        'serverSide': true,
        'ajax': '/api/averiass/?format=datatables',
        'columns': [
            /*{
                'data': 'folio.folio', "fnCreatedCell": function (nTd, sData, oData, iRow, iCol) {
                    $(nTd).html("<a href='/tecnicos/averia/detalle/" + oData.folio.folio + "' " +
                        "class='btn btn-outline-danger btn-circle btn-xs'>" + oData.folio.folio + "</a>");
                }
            }*/
            {'data': 'folio.folio'},
            {'data': 'folio.lugar.nombre'},
            {'data': 'folio.fechatg'},
            {'data': 'fechasolucion'},
            {
                'data': null, "fnCreatedCell": function (nTd, sData, oData, iRow, iCol) {
                    $(nTd).html(tiempo(oData.fechasolucion, oData.folio.fechatg))
                }
            },
            {'data': 'tecnicoguar.username'},
            {'data': 'atendidapor'},
            {'data': 'trabajo'},
            // {'data': null},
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
        // 'lengthChange': false,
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


function tiempo(fechai, fechaf) {
    let fecha1 = moment(fechai);
    let fecha2 = moment(fechaf);
    let diferenciaf = fecha1.diff(fecha2, 'minutes',);
    // return console.log(fecha1.diff(fecha2, 'days', ));
    return moment.duration(diferenciaf, 'minutes',).humanize()
}
