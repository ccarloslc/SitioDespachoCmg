moment.locale('es');

function fecha_format(fecha, formato = 'en-GB') {
    return new Date(fecha).toLocaleString(formato)
}

export async function cargarDetalle() {
    const lsidgee = await localStorage.getItem("wpIdGEE"),
        $aside = document.querySelector('.opgee-details'),
        $h3 = document.querySelector('h3 #titulo'),
        $tecnico = document.querySelector('#tecnico');
    try {
        const res = await fetch(`/tecnicos/opgee/detalle/${lsidgee}/api/`),
            json = await res.json();
        if (!res.ok) throw {status: res.status, statusText: res.statusText}
        $h3.innerHTML = `${json.gee.idgee}`
        $tecnico.innerHTML = `${json.tecnico.full_name}`
        $aside.innerHTML = `
      <small><b>GEE</b></small>
      <small>${json.gee.idgee}</small>
      <small><b>FECHA INICIO</b></small>
      <small>${fecha_format(json.fecha_ini)}</small>
      <small><b>FECHA FIN</b></small>
      <small>${fecha_format(json.fecha_fin)}</small>
      <small><b>TIPO</b></small>
      <small>${json.tipo}</small>
      <small><b>HORAMETRO INICIAL</b></small>
      <small>${json.horametro_ini}</small>
      <small><b>HORAMETRO FINAL</b></small>
      <small>${json.horametro_fin}</small>
      <small><b>METROCONTADOR</b></small>
      <small>${json.metro_cont ? json.metro_cont : "No se toma"}</small>
      <small><b>TIEMPO DE TRABAJO</b></small>
      <small>${json.tiempo_trab}</small>
      <small><b>ENERGÍA GENERADA</b></small>
      <small>${json.energ_gen} kw/h</small>
      <small><b>CONSUMO</b></small>
      <small>${json.combust_cons} litros</small>
      <small><b>EXISTENCIA</b></small>
      <small>${json.combust_exist} litros</small>
      <small><b>Observacion</b></small>
      <small>${json.observaciones}</small>
      `
    } catch (err) {
        console.log(err)
    }
}