import {getCookie, DtEsLanguage} from "../modulos.js";

// Configuración global
const API_BASE = '/apagon/estadisticas';
const d = document;

// Elementos DOM
const $form = d.querySelector("#formulario");

// Estado de la aplicación
const appState = {
    loading: false,
    lastFechai: '',
    lastFechaf: ''
};

// Función para mostrar feedback al usuario showFeedback
window.showFeedback = (message, type = 'error') => {
    // Eliminar feedback anterior
    const existingFeedback = d.querySelector('.global-feedback');
    if (existingFeedback) existingFeedback.remove();

    const feedbackEl = d.createElement('div');
    feedbackEl.className = `global-feedback alert alert-${type}`;
    feedbackEl.textContent = message;
    feedbackEl.style.cssText = `
    position: fixed;
    top: 20px;
    right: 20px;
    z-index: 10000;
    padding: 15px;
    border-radius: 5px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  `;

    d.body.appendChild(feedbackEl);

    // Auto-ocultar después de 5 segundos
    setTimeout(() => feedbackEl.remove(), 2000);
};

// Cargar ambos conjuntos de datos en paralelo
const loadAllData = async (fechai, fechaf) => {
    // Solo cargar si las fechas cambiaron
    if (fechai === appState.lastFechai && fechaf === appState.lastFechaf) {
        return;
    }

    appState.loading = true;

    try {
        await Promise.all([]);

        // Actualizar estado solo si la carga es exitosa
        appState.lastFechai = fechai;
        appState.lastFechaf = fechaf;

    } catch (err) {
        console.error('Error loading all data:', err);
        showFeedback('Error al cargar datos. Intente nuevamente.');
    } finally {
        appState.loading = false;
    }
};

// Inicialización
const init = () => {
    // Prevenir submit del formulario
    $form.addEventListener("submit", ev => ev.preventDefault());

    // SOLUCIÓN CORREGIDA: Usar jQuery para eventos de daterangepicker
    if (typeof $ !== 'undefined') {
        $('#fecha-rango').on('apply.daterangepicker', function (ev, picker) {
            const fechai = picker.startDate.format('YYYY-MM-DD');
            const fechaf = picker.endDate.format('YYYY-MM-DD');

            // Solo cargar si las fechas cambiaron
            if (fechai !== picker.oldStartDate.format('YYYY-MM-DD') ||
                fechaf !== picker.oldEndDate.format('YYYY-MM-DD')) {
                loadAllData(fechai, fechaf);
            }
        });
    } else {
        console.error('jQuery no está disponible. El cambio de fecha no funcionará.');
    }

    // Cargar datos iniciales
    const today = new Date().toISOString().split('T')[0];
    loadAllData(today, today);

};

// Iniciar la aplicación
init();