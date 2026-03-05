import {getCookie} from "../modulos.js";

export default async function saveForm(ev) {
    const csrftoken = getCookie('csrftoken'),
        options = {
            method: "POST",
            headers: {
                'X-CSRFToken': csrftoken,
                "Content-Type": "application/json;charset=utf-8"
            },
            body: JSON.stringify({
                fechai: ev.target.fechai.value,
                fechaf: ev.target.fechaf.value,
                tipo: ev.target.tipo.value,
                horametro_ini: ev.target.horametro_ini.value,
                horametro_fin: ev.target.horametro_fin.value,
                combust_cons: ev.target.combust_cons.value,
                supervisor: ev.target.supervisor.value,
                observaciones: ev.target.observaciones.value,
            })
        };

    try {
        const res = await fetch(`/tecnicos/opgee/insertar/api/`,options),
            json = await res.json();
        if (!res.ok) throw {status: res.status, statusText: res.statusText}
    } catch (err) {
        console.log(err)
    } finally {
        cargarDatos(null, null)
    }
}