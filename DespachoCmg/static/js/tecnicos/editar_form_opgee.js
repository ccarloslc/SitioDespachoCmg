import {getCookie} from "../modulos.js";

const $divvalhelp = document.querySelector(".divvalhelp"),
    $validhelp = document.querySelector(".validhelp");

export async function geteditarGEE() {
    const edidgee = await localStorage.getItem("edidgee"),
        $gselect = document.querySelector('#edgee'),
        $tselect = document.querySelector('#tipo'),
        $fiinputs = document.querySelector('#fechai'),
        $hiinputs = document.querySelector('#horai'),
        $hfinputs = document.querySelector('#horametro_fin'),
        $mcinputs = document.querySelector('#metro_cont'),
        $ccinputs = document.querySelector('#combust_cons'),
        $sinputs = document.querySelector('#supervisor'),
        $otexarea = document.getElementById('edtobservaciones');
    try {
        const res = await fetch(`/tecnicos/opgee/actualizar/${edidgee}/api/`),
            json = await res.json();

        if (!res.ok) throw {status: res.status, statusText: res.statusText}
        $gselect.value = json.gee;
        $tselect.value = json.tipo;
        $fiinputs.value = new Date(json.fecha_ini).toISOString().split('T')[0];
        $hiinputs.value = new Date(json.fecha_ini).toLocaleTimeString('en-GB');
        $hfinputs.value = json.horametro_fin;
        $mcinputs.value = json.metro_cont;
        $ccinputs.value = json.combust_cons;
        $sinputs.value = json.supervisor;
        $otexarea.innerHTML = json.observaciones;
    } catch (err) {
        console.log(err)
    }
}

export async function sendEditarForm(ev, csrftoken) {

    try {
        const edidgee = await localStorage.getItem("edidgee"),
            options = {
                method: "PUT",
                headers: {
                    'X-CSRFToken': csrftoken,
                    "Content-Type": "application/json;charset=utf-8"
                },
                body: JSON.stringify({
                    gee: ev.target.gee.value,
                    fecha_ini: ev.target.fechai.value + "T" + ev.target.horai.value,
                    tipo: ev.target.tipo.value,
                    horametro_fin: ev.target.horametro_fin.value,
                    metro_cont: ev.target.metro_fin.value,
                    combust_cons: ev.target.combust_cons.value,
                    supervisor: ev.target.supervisor.value,
                    observaciones: ev.target.observaciones.value
                })
            };

        const res = await fetch(`/tecnicos/opgee/actualizar/${edidgee}/api/`, options),
            json = await res.json();
        if (!res.ok) throw {status: res.status, statusText: json}
        location.hash = "#cerrar"
    } catch (err) {
    console.log(err)
        validaCampo(err,'fecha_ini')
        validaCampo(err,'horametro_fin')
        validaCampo(err,'metro_cont')

    } finally {
    }
}

function validaCampo(err,campo) {
    if (!err.statusText[campo]) return false
    if (err.statusText[campo]) {
        $validhelp.innerHTML = err.statusText[campo][0]
        $divvalhelp.classList.remove("none")
        setTimeout(() => {
            $divvalhelp.classList.add("none");
            $validhelp.innerHTML = "";
        }, 4000);
    }
}