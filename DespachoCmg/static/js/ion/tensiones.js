import {getCookie, PI} from "../modulos.js";

const d = document,
    $table = d.querySelector(".crud-table"),
    $table1 = d.querySelector(".crud-table1"),
    $table2 = d.querySelector(".crud-table2"),
    $tbody = $table.querySelector('tbody'),
    $tbody1 = $table1.querySelector('tbody'),
    $tbody2 = $table2.querySelector('tbody'),
    $template = d.getElementById("crud-template").content,
    $template1 = d.getElementById("crud-template1").content,
    $template2 = d.getElementById("crud-template2").content,
    $panel = d.querySelector(".panel"),
    $panelbody = d.querySelector(".panel-body"),
    $div = d.createElement("div"),
    $span = d.createElement("span"),
    $spantitle = d.querySelector('h4 span'),
    $fragment = d.createDocumentFragment(),
    $fragment1 = d.createDocumentFragment(),
    $fragment2 = d.createDocumentFragment(),
    $form = d.querySelector("#formulario"),
    $selectsub = d.getElementById("select-subest"),
    $selectdesc = d.getElementById("select-desc"),
    $btnsubmit = d.querySelector("#btnsubmit"),
    $perr = d.querySelector("#perr");

function convertDateFormat(string) {
    return string.split('/').reverse().join('-');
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
    fetch(`/ion/totalizador/api/?id_sub=${subest}`)
        .then(res => res.ok ? res.json() : Promise.reject(res))
        .then(json => {
            let $options = `<option value="">Elige un desconectivo</option>`, i = 0;
            json.results.forEach(el => $options += `<option value="${el.codigo}">${el.codigo}</option>`
            );
            $selectdesc.innerHTML = $options;
        })
        .catch(err => {
            console.log(err)
            let message = err.statusText || "Ocurrió un error";

        })
}

const getData = async (csrftoken, fechai, fechaf, codigo, subest) => {
    $panel.classList.add('panel-loading');
    $div.classList.add("panel-loader");
    $span.classList.add("spinner-small");
    $div.appendChild($span);
    $panelbody.appendChild($div);
    $form.setAttribute("method", "GET");
    try {
        let res = await fetch(`/ion/tensiones/api/?fechai=${fechai}&fechaf=${fechaf}&codigo=${codigo}&subest=${subest}`, {
                method: "GET",
                headers: {
                    'X-CSRFToken': csrftoken,
                    'X-Requested-With': "XMLHttpRequest"
                }
            }),
            json = await res.json();

        if (!res.ok) throw {status: res.status, statusText: res.statusText};
        moment.locale('es');
        $spantitle.innerHTML = moment(json.min_5[0].fecha).format('L')

        json.min_5.forEach(el => {
            $template1.querySelector(".fecha").textContent = moment(el.fecha).format('L') + " " + moment(el.fecha).format('LT');
            $template1.querySelector(".vab").textContent = (el.Vab).toFixed(2);
            $template1.querySelector(".vbc").textContent = (el.Vbc).toFixed(2);
            $template1.querySelector(".vca").textContent = (el.Vca).toFixed(2);
            let $clone1 = d.importNode($template1, true);
            $fragment1.appendChild($clone1);
        });
        json.max_5.forEach(el => {
            $template2.querySelector(".fecha").textContent = moment(el.fecha).format('L') + " " + moment(el.fecha).format('LT');
            $template2.querySelector(".vab").textContent = (el.Vab).toFixed(2);
            $template2.querySelector(".vbc").textContent = (el.Vbc).toFixed(2);
            $template2.querySelector(".vca").textContent = (el.Vca).toFixed(2);
            let $clone2 = d.importNode($template2, true);
            $fragment2.appendChild($clone2);
        });
        console.log(json.prom_dia)
            $template.querySelector(".horario").textContent = "Dia";
            $template.querySelector(".vab").textContent = json.prom_dia[0].toFixed(2);
            $template.querySelector(".vbc").textContent = json.prom_dia[1].toFixed(2);
            $template.querySelector(".vca").textContent = json.prom_dia[2].toFixed(2);
            let $clone = d.importNode($template, true);
            $fragment.appendChild($clone);
            $table.querySelector("tbody").appendChild($fragment);
            $template.querySelector(".horario").textContent = "Noche";
            $template.querySelector(".vab").textContent = json.prom_noche[0].toFixed(2);
            $template.querySelector(".vbc").textContent = json.prom_noche[1].toFixed(2);
            $template.querySelector(".vca").textContent = json.prom_noche[2].toFixed(2);
            $clone = d.importNode($template, true);
            $fragment.appendChild($clone);
            $table.querySelector("tbody").appendChild($fragment);
        $table1.querySelector("tbody").appendChild($fragment1);
        $table2.querySelector("tbody").appendChild($fragment2);


        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div)
    } catch (err) {
        let message = err.statusText || "Ocurrió un error";
        console.log(err)
        $panel.classList.remove('panel-loading');
        $panelbody.removeChild($div);

        $perr.classList.remove("d-none")
        setTimeout(() => {
            $perr.classList.add("d-none")
        }, 3000);
    }
}

$form.addEventListener("submit", async ev => {
    ev.preventDefault();
    const csrftoken = getCookie('csrftoken'),
        fecha = ev.target.daterange.value,
        fechai = convertDateFormat(fecha.substring(0, 10)),
        fechaf = convertDateFormat(fecha.substring(13, 23)),
        codigo = ev.target.desc.value,
        subest = ev.target.subest.value;
    $panel.classList.add('panel-loading');
    $div.classList.add("panel-loader");
    $span.classList.add("spinner-small");
    $div.appendChild($span);
    $panelbody.appendChild($div);
    $form.setAttribute("method", "GET");
    $tbody.innerHTML = "";
    $tbody1.innerHTML = "";
    $tbody2.innerHTML = "";

    getData(csrftoken, fechai, fechaf, codigo, subest);
});

d.addEventListener("DOMContentLoaded", loadSubest)
$selectsub.addEventListener("change", ev => loadDesc(ev.target.value));
$selectdesc.addEventListener("change", () => $btnsubmit.classList.remove('d-none'));







