export function fromLocalStorage(key) {
  return localStorage.getItem(key)
}

export default function cargarDatos(usuario_id = null, grupo = null) {
  moment.locale('es');
  console.log(usuario_id)

  function tiempo(fechai, fechaf) {
    let fecha1 = moment(fechai);
    let fecha2 = moment(fechaf);
    let diferenciaf = fecha1.diff(fecha2, 'minutes',);
    return moment.duration(diferenciaf, 'minutes',).humanize()
  }

  function formatFecha(fecha) {
    return new Date(fecha).toLocaleString('en-GB')
  }


  $("#data-table-opgee").DataTable({
    'serverSide': true,
    'ajax': '/tecnicos/opgee/listar/api/?format=datatables',
    'columns': [
      {'data': 'id'},
      {'data': 'fecha_ini'},
      {'data': 'fecha_fin'},
      {'data': 'tiempo_trab'},
      {'data': 'tipo'},
      {'data': 'combust_cons'},
    ],
    "aoColumnDefs": [
      {
        "aTargets": [0],
        "mData": "id",
        "mRender": function (nTd, sData, oData, iRow, iCol) {
          return `<a href='#opgee-'
                    class="btn btn-outline-success btn-circle btn-xs"
                    data-folio="${oData.id}">${oData.id}</a>`;
        }
      },
      {
        "aTargets": [1],
        "mData": "id",
        "mRender": function (nTd, sData, oData, iRow, iCol) {
          return formatFecha(oData.fecha_ini);
        }
      },
      {
        "aTargets": [2],
        "mData": "id",
        "mRender": function (nTd, sData, oData, iRow, iCol) {
          return formatFecha(oData.fecha_fin);
        }
      },
    ],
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