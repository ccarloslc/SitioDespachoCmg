import {DtEsLanguage, DTpaginacion} from "../modulos.js";

// const d = document,
//     $tabla1 = d.querySelector("#tabla1"),
//     $tituloTabla=d.querySelector("#titulo-tabla").textContent;
let datatable1,
    dataTable1IsInit = false;

DTpaginacion(4)

function setdtsearch() {
    $('#tabla1 tfoot th.dtsearch').each(function () {
        let title = $(this).text();
        $(this).html('<input type="search" class="form-control form-control-sm" placeholder="Buscar ' + title + '" />');
    });
}

window.initDatatableQt = async () => {
	try {
		let state = dataTable1IsInit ? datatable1.state() : null;
		if (dataTable1IsInit) {
			datatable1.destroy();
		}

		setdtsearch();
		datatable1 = $('#tabla1').DataTable({
			pageLength: 10,
			dom: '<"dataTables_wrapper dt-bootstrap"<"row"<"col-xl-12 d-flex d-sm-flex d-xl-flex justify-content-between"<"d-block d-lg-inline-flex mr-0 mr-sm-1"l><"d-block d-lg-inline-flex"B>>>t<"row"<"col-sm-5"i><"col-sm-7"p>>>',
			//order: [[0, 'asc']],
			buttons: [
				{
					extend: 'copy',
					text: '<i class="glyphicon glyphicon-print"></i><span>Copiar</span>'
				},
				{
					extend: 'print',
					title: function () {

						return `<span style="position: relative; top: -200px; left:12%">UEB DESPACHO <br>
								<small>Circunvalación Norte Km 4 1/2, Ciudad Camagüey, Cuba</small></span><br>
								<span style="position: relative;top:-130px;left:74%"><small>Fecha reporte: <u>${localStorage.getItem('fecha_get')}</u></small></span><br>
								<span style="position: relative;top:-100px;left:5%">Quejas | ${document.querySelector("#titulo-tabla").textContent}</span>`
					},
					text: '<i class="glyphicon glyphicon-print"></i><span>Imprimir</span>',
					customize: function (win) {
						$(win.document.body).addClass('white-bg')
							.css('font-size', '16px')
							.prepend('<img alt="Sin Imagen" src="./../../../static/img/headerlogo.png" style="position:relative; top:10px; left:0;" />'
							);
						$(win.document.body).find('table')
							.addClass('compact')
							.css('font-size', 'inherit')
							.css('width', '93%')
							.css('margin-left', '50px')
							.css('position', 'absolute')
							.css('top', '285px')
							.removeClass("table-responsive-sm")
							.removeClass("table-responsive-md")
						;
					}
				}
			],
			initComplete: function () {
				// Apply the search
				this.api().columns().every(function () {
					let that = this;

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
			language: DtEsLanguage,
		});
		if (state) {
		  datatable1.columns().search(''); // Limpiar búsquedas previas
		  datatable1.state.load(state);
		}
		dataTable1IsInit = true;
	  } catch (error) {
		console.error('Error inicializando DataTable:', error);
		
	  }
}

// $table1.classList.add("table-responsive-sm", "table-responsive-md")
document.addEventListener("DOMContentLoaded", () => {
    initDatatableQt();
    // $table1.classList.add("table-responsive-sm", "table-responsive-md")
});

document.addEventListener('htmx:afterSettle', function(ev) {
  if (ev.detail.elt.id === 'panel-quejas' || ev.detail.elt.querySelector('#tabla1')) {
    initDatatableQt();
  }
});