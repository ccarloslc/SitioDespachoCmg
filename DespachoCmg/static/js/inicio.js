function datos_inicio(usuario, grupo = '') {
    if (usuario !== 'AnonymousUser') {
        if (grupo.substring(25, 40) === 'Administradores' || grupo.substring(25, 33) === 'Tecnicos') {
            $("#data-table-inicio").DataTable({
                'serverSide': true,
                'ajax': '/api/inicio/?format=datatables',
                'columns': [
                    {'data': 'id'},
                    {'data': 'usuario.username'},
                    {'data': 'fechatg'},
                    {'data': 'observacion'},
                    // {'data': null},
                ],
                'responsive': true,
                'searching': false,
                'lengthChange': false,
                // paging: false,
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
        }else {
        $('#data-table-inicio').html('No esta autorizado a ver estos datos')
    }

    } else {
        $('#data-table-inicio').html('No esta autorizado a ver estos datos')
    }


    // Llenado de las Averías
    let endpoint = '/busqueda/probado_rf/?format=json';
    $.ajax({
        type: 'GET',
        url: endpoint,
        dataType: 'json',
        data: {},
        success: datos_recibidos
    });

    function datos_recibidos(datos) {

        let c_av = datos.c_av,
            c_avp = datos.c_avp,
            c_avs = datos.c_avs,
            c_avc = datos.c_avc,
            porc_ave = (c_avs * 100 / c_av).toPrecision(3) + "%",
            diarios = datos.diarios,
            htmlString = "";

        //-----------------------------
        $('#t-averias').html(c_av);
        $('#p-averias').html(c_avp);
        $('#s-averias').html(c_avs);
        $('#c-averias').html(c_avc);
        $('#progress-bar-av').css('width', porc_ave);
        $('#a_por').html(porc_ave)
        //    --------------------------
    }

    //-----------------------------

}