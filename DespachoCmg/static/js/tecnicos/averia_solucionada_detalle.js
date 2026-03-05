moment.locale('es');

function tiempo(fechai, fechaf) {
  let fecha1 = moment(fechai);
  let fecha2 = moment(fechaf);
  let diferenciaf = fecha1.diff(fecha2, 'minutes',);
  // return console.log(fecha1.diff(fecha2, 'days', ));
  return moment.duration(diferenciaf, 'minutes',).humanize()
}

const d = document,
  $cardheader = d.querySelector(".card-header"),
  $cardblock = d.querySelector(".card-block"),
  $cardtitle = d.querySelector(".card-title"),
  $cardfooter = d.querySelector(".card-footer"),
  lsfolio = localStorage.getItem("wpAveriaFolio"),
  origen=location.origin;

const getData = async (folio) => {
  try {
    const res = await fetch(`/tecnicos/averia/solucionada/detalle/${folio}/api/`),
      json = await res.json();
    if (!res.ok) throw {status: res.status, statusText: res.statusText}
    $cardtitle.innerHTML=`Datos de Averia Folio ${json.folio.folio}`
    $cardtitle.nextElementSibling.innerHTML = `
      <ul class="list-group list-group-flush">
        <li class="list-group-item">Fecha: ${json.folio.fechatg}</li>
        <li class="list-group-item">Tecnico: ${json.folio.recepcionadopor.username}</li>
        <li class="list-group-item">Lugar: ${json.folio.lugar.nombre}</li>
        <li class="list-group-item">Equipo: ${json.folio.equipo.nombre}</li>
        <li class="list-group-item">Descripción: ${json.folio.descripcion}</li>
        <li class="list-group-item">Fecha de solución: ${json.fechasolucion}</li>
        <li class="list-group-item">Tecnico que cierra la averia: ${json.tecnicoguar.username}</li>
        <li class="list-group-item">Atendida por: ${json.atendidapor}</li>
        <li class="list-group-item">Trabajo realizado: ${json.trabajo}</li>
      </ul>
    `
    $cardfooter.innerHTML = `Tiempo en solucionar: ${tiempo(json.folio.fechatg, json.fechasolucion)}`
  } catch (err) {
    console.log(err)
  }
}

getData(lsfolio)