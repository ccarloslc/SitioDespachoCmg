import {getCookie, PI} from "../modulos.js";

const d = document,
    $table1 = d.querySelector(".crud-table1"),
    $tbody1 = $table1.querySelector('tbody'),
    $template1 = d.getElementById("crud-template1").content,
    $panel = d.querySelector(".panel"),
    $panelbody = d.querySelector(".panel-body"),
    $div = d.createElement("div"),
    $span = d.createElement("span"),
    $spantitle = d.querySelector('h4 span'),
    $fragment1 = d.createDocumentFragment(),
    $form = d.querySelector("#formulario");

function convertDateFormat(string) {
    return string.split('/').reverse().join('-');
}

const getData = async () => {
    $panel.classList.add('panel-loading');
    $div.classList.add("panel-loader");
    $span.classList.add("spinner-small");
    $div.appendChild($span);
    $panelbody.appendChild($div);
    $form.setAttribute("method", "GET");
    try {
        let res = await fetch(`/informacion_dnc/combustible_sa/api/`),
            json = await res.json();

        if (!res.ok) throw {status: res.status, statusText: res.statusText};
        moment.locale('es');
        json.results.forEach(el => {
            $template1.querySelector(".fecha").textContent = moment(el.fecha).utc().format('L');
            $template1.querySelector(".cons-diesel").textContent = (el.cons_diesel);
            $template1.querySelector(".opciones").innerHTML = `<btn class="btn btn-block btn-primary btn-sm editar" 
                                                                              data-fecha="${el.fecha}">Seleccionar</btn>`;
            // $template1.querySelector(".max-dem").textContent = (el.max_dem);
            // $template.querySelector(".lugar").textContent = el.nombre;

            let $clone = d.importNode($template1, true);
            $fragment1.appendChild($clone);
        });
        $table1.querySelector("tbody").appendChild($fragment1);
        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div)
    } catch (err) {
        let message = err.statusText || "Ocurrió un error";
        console.log(message)
        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div);
    }
}

$form.addEventListener("submit", async ev => {
    ev.preventDefault();

    try {
        let csrftoken = getCookie('csrftoken'),
            options = {
                method: "PATCH",
                headers: {
                    'X-CSRFToken': csrftoken,
                    "Content-Type": "application/json;charset=utf-8"
                },
                body: JSON.stringify({
                    cons_diesel: ev.target.cons_diesel.value
                })
            },
            ffecha = ev.target.fecha.value,
            res = await fetch(`/informacion_dnc/combustible_sa/update/${ffecha}/api/`, options),
            json = await res.json();
        if (!res.ok) throw {status: res.status, statusText: res.statusText};
    } catch (err) {
        let message = err.statusText || "Ocurrió un error";
        $form.insertAdjacentHTML("afterend", `<p><b>Error ${err.status}: ${message}</b></p>`);
    }
    $tbody1.innerHTML = "";
    // $tbody2.innerHTML = "";

    getData();
});

d.addEventListener("DOMContentLoaded", getData)
d.addEventListener('click', ev => {
    if (ev.target.matches(".editar")) {
        $spantitle.innerHTML = moment(ev.target.dataset.fecha).utc().format('LL')
        $form.fecha.value = ev.target.dataset.fecha
        // $form.cons_diesel.value = ev.target.text + ' 00:00:00'
    }
})








