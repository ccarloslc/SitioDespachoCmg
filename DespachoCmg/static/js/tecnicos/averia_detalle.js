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
  lsfolio = localStorage.getItem("wpAveriaFolio");


const getData = async (folio) => {
  try {
    const res = await fetch(`/tecnicos/averia/pendiente/detalle/${folio}/api/`),
      json = await res.json();
    if (!res.ok) throw {status: res.status, statusText: res.statusText}
    $cardtitle.innerHTML=`Datos de Averia Folio ${json.folio}`
    $cardtitle.nextElementSibling.innerHTML = `
      <ul class="list-group list-group-flush">
        <li class="list-group-item">Fecha: ${json.fechatg}</li>
        <li class="list-group-item">Tecnico: ${json.recepcionadopor.username}</li>
        <li class="list-group-item">Lugar: ${json.lugar.nombre}</li>
        <li class="list-group-item">Equipo: ${json.equipo.nombre}</li>
        <li class="list-group-item">Descripción: ${json.informadapor}</li>
        <li class="list-group-item">Descripción: ${json.informadoa}</li>
        <li class="list-group-item">Descripción: ${json.descripcion}</li>
      </ul>
    `
    $cardfooter.innerHTML = `Tiempo Pendiente: ${tiempo(moment().format(), json.fechatg)}`
  } catch (err) {
    console.log(err)
  }
}

getData(lsfolio)