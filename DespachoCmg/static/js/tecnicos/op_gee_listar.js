import {getCookie, PI} from "../modulos.js";
import {cargarDetalle} from "./op_gee_detalle.js";
import {sendForm} from "./opgee_form.js";
import {geteditarGEE, sendEditarForm} from "./editar_form_opgee.js";


const $form = document.querySelector(".insert-form"),
  $edform = document.querySelector(".edit-form"),
  csrftoken = getCookie('csrftoken');
let tabla;

function tiempo(fechai, fechaf) {
  let fecha1 = moment(fechai);
  let fecha2 = moment(fechaf);
  let diferenciaf = fecha1.diff(fecha2, 'minutes',);
  return moment.duration(diferenciaf, 'minutes',).humanize()
}

function cargarDatos(usuario_id = null, grupo = null) {
  moment.locale('es');

  tabla = $("#table-opgee-listar").DataTable({
    'serverSide': true,
    'contentType': "application/json",
    'ajax': '/tecnicos/opgee/listar/api/?format=datatables', 
    'columns': [
      {'data': 'id'},
      {'data': 'gee.idgee'},
      {'data': 'tipo'},
      {'data': 'fecha_ini'},
      {'data': 'fecha_fin'},
      {'data': 'horametro_ini'},
      {'data': 'horametro_fin'},
      {'data': 'tiempo_trab'},
      {'data': 'energ_gen'},
      {'data': 'combust_cons'},
      {'data': 'combust_exist'},
      {
        'data': null,
        render: function (nTd, sData, oData, iRow, iCol) {
          return `<span><a href="#idEditar"
            class="btn btn-sm btn-warning width-100 m-r-2"
            data-id="${oData.id}">Editar</a></span>`;
            }
      },
    ],
    "aoColumnDefs": [
      {
        "aTargets": [0],
        "mData": "id",
        "mRender": function (nTd, sData, oData, iRow, iCol) {
          return `<a href="#idopgee" 
                    class="btn btn-outline-success btn-circle btn-xs" 
                    data-folio="${oData.id}">${oData.id}</a>`;
        }
      },
      {
        "aTargets": [3],
        "mData": "id",
        "mRender": function (nTd, sData, oData, iRow, iCol) {
          return new Date(oData.fecha_ini).toLocaleString('en-GB');
        }
      },
      {
        "aTargets": [4],
        "mData": "id",
        "mRender": function (nTd, sData, oData, iRow, iCol) {
          return new Date(oData.fecha_fin).toLocaleString('en-GB');
        }
      }
    ],
    'responsive': true,
    // 'searching': false,
    // 'lengthChange': false,
    // 'paginate': false,
    'order': [[0, "desc"]],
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

function recargarTabla(tabla){
  tabla.ajax.reload()
}

$form.addEventListener("submit", async ev => {
  ev.preventDefault()
  sendForm(ev, csrftoken)
  // console.log('Hola Aqui insertar')
setTimeout(() => {
    recargarTabla(tabla)
}, 1200)
});

$edform.addEventListener("submit", async ev => {
    ev.preventDefault()
    sendEditarForm(ev, csrftoken)
    setTimeout(() => {
        recargarTabla(tabla)
    }, 1200);
});

document.addEventListener("click", (ev) => {
    if (!ev.target.matches(".btn-outline-success")) return false
    localStorage.setItem("wpIdGEE", ev.target.dataset.folio)
    cargarDetalle();
})

document.addEventListener("click", (ev) => {
    if (!ev.target.matches(".btn-warning")) return false
    localStorage.setItem("edidgee", ev.target.dataset.id)
    geteditarGEE();
})

// Promise.all([
  // fetch('/tecnicos/opgee/listar/api/'),
  // fetch('/tecnicos/gee/listar/api/'),
  // fetch('/tecnicos/gee/detalle/1/api/')
  // fetch('/tecnicos/gee/detalle/2/api/')
// ])
//   .then((responses) => Promise.all(responses.map((res) => res.json())))
//   .then((json) => {
    // console.log(json)
//   })
//   .catch((err) => {
//     console.log(err)
//     let message = err.statusText || "Hay algo incorrecto con la API"
//     console.log(message)
//   })

document.addEventListener("DOMContentLoaded", cargarDatos)
