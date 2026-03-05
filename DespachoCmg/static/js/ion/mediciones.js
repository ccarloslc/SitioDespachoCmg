import {getCookie, DtEsLanguage} from "../modulos.js";

const d = document,
    $form = d.querySelector("#formulario"),
    $selectsub = d.getElementById("select-subest"),
    $selectdesc = d.getElementById("select-desc"),
    $btnsubmit = d.querySelector("#btnsubmit");


window.convertDateFormat = function (string) {
    return string.split('/').reverse().join('-');
}


window.norm_tension = function (vll, min = 100, max = 5000) {
    return (vll > min && vll < max) ? ((vll) / 100).toFixed(2) : ((vll) / 1000).toFixed(2);
}

function loadSubest() {
    fetch("/ion/subestaciones/api")
        .then(res => res.ok ? res.json() : Promise.reject(res))
        .then(json => {
            let $options = `<option value="">Elige una S/E</option>`;
            json.results.forEach(el => $options += `<option value="${el.pk}">${el.nombre}</option>`);
            $selectsub.innerHTML = $options;
        })
        .catch(err => {
            console.log(err)
            let message = err.statusText || "Ocurrió un error";

        })
}

function loadDesc(subest) {
    fetch(`/ion/desc_q/api/?id_sub=${subest}`)
        .then(res => res.ok ? res.json() : Promise.reject(res))
        .then(json => {
            let $options = `<option value="">Elige un desconectivo</option>`, i = 0;
            json.results.forEach(el => $options += `<option value="${el.codigo}">${el.codigo}</option>`
            );
            $selectdesc.innerHTML = $options;
        })
        .catch(err => {
            let message = err.statusText || "Ocurrió un error";
            console.log(message)

        })
}

$form.addEventListener("submit", async ev => {
    ev.preventDefault();
    const csrftoken = getCookie('csrftoken'),
        codigo = ev.target.desc.value;
    $form.setAttribute("method", "GET");

    localStorage.setItem("desc", codigo);
});

d.addEventListener("DOMContentLoaded", () => {
    loadSubest();
})


$selectsub.addEventListener("change", ev => loadDesc(ev.target.value));
$selectdesc.addEventListener("change", () => $btnsubmit.classList.remove('d-none'));







