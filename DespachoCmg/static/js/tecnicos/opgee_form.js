import {getCookie} from "../modulos.js";

export async function sendForm(ev, csrftoken) {

  try {
  const //csrftoken = getCookie('csrftoken'),
    options = {
      method: "POST",
      headers: {
        'X-CSRFToken': csrftoken,
        "Content-Type": "application/json;charset=utf-8"
      },
      body: JSON.stringify({
        gee:ev.target.gee.value,
        fecha_ini: ev.target.fechai.value+"T"+ev.target.horai.value,
        tipo: ev.target.tipo.value,
        horametro_fin: ev.target.horametro_fin.value,
        metro_cont: ev.target.metro_fin.value,
        supervisor: ev.target.supervisor.value,
        observaciones: ev.target.observaciones.value
      })
    };


    const res = await fetch(`/tecnicos/opgee/insertar/api/`, options),
      json = await res.json();
     if (!res.ok) throw {status: res.status, statusText: json}
    location.hash = '#cerrar'
  } catch (err) {
    validaCampo(err, 'fecha_ini')
    validaCampo(err, 'horametro_fin')
    validaCampo(err, 'metro_cont')
  } finally {
    // cargarDatos(null, null)
  }
}

function validaCampo(err, campo) {
    if (!err.statusText[campo]) return false
    const $divvalhelp = document.querySelector(".divvalhelp"),
        $validhelp = document.querySelector(".validhelp");
    if (err.statusText[campo]) {
        $validhelp.innerHTML = err.statusText[campo][0]
        $divvalhelp.classList.remove("none")
        setTimeout(() => {
            $divvalhelp.classList.add("none");
            $validhelp.innerHTML = "";
        }, 5000);
    }
}