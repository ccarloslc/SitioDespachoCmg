function diarioCargarDatosDt(usuario_id, grupo) {
    const d = document,
     $creadiario = d.querySelector("#crea-diario");

    if (grupo.includes("Administradores")  || (grupo.includes("Tecnicos"))){
        $creadiario.classList.remove("disabled")
    }

    $("#data-table-diario").DataTable({
        'serverSide': true,
        'ajax': '/api/diarios/?format=datatables',
        'columns': [
            {'data': 'id'},
            {'data': 'usuario.username'},
            {'data': 'fechatg'},
            {'data': 'observacion'},
            {'data': null},
        ],
        "aoColumnDefs": [
            {
                "aTargets": [4],
                "mData": "id",
                "mRender": function (data, type, full) {
                    if (full.usuario.id === usuario_id) {
                        return '<a href="/tecnicos/diario_editar/' + data.id + '" class="btn btn-outline-danger width-100 btn-block m-auto">Editar</a>';
                    } else {
                        return '<a href="/tecnicos/diario_editar/' + data.id + '" class="btn btn-outline-danger width-100 btn-block disabled m-auto">Editar</a>';
                    }
                }
            }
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

    let pantalla = screen.width;
    th_tabla = document.querySelectorAll('#data-table-diario thead tr th');
    if (pantalla > 576) {
        th_tabla[3].innerHTML = 'Observación';
        th_tabla[4].innerHTML = 'Opciones'
    }
}