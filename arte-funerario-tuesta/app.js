const $ = id => document.getElementById(id);
const abrir = t => window.open('https://wa.me/34648478773?text=' + encodeURIComponent(t), '_blank', 'noopener');

// Fotos opcionales: si existe img/<nombre>.jpg se muestra sola.
document.querySelectorAll('[data-foto]').forEach(el => {
  const i = new Image();
  i.onload = () => { el.style.backgroundImage = `url("${el.dataset.foto}")`; el.classList.add('con-foto'); };
  i.src = el.dataset.foto;
});

const pintar = () => {
  $('p-nombre').textContent = $('i-nombre').value || 'Nombre y apellidos';
  $('p-fechas').textContent = ($('i-nac').value || 'Fecha') + ' — ' + ($('i-fal').value || 'Fecha');
  $('p-ded').textContent = $('i-ded').value || 'Su dedicatoria';
  $('placa').className = 'placa ' + document.querySelector('[name=piedra]:checked').value;
};
$('f-ins').addEventListener('input', pintar);
$('f-ins').addEventListener('submit', e => {
  e.preventDefault();
  const fondo = document.querySelector('[name=piedra]:checked').parentElement.textContent.trim();
  abrir(`Hola, quería presupuesto para esta inscripción:\nNombre: ${$('i-nombre').value}\nFechas: ${$('i-nac').value} - ${$('i-fal').value}\nDedicatoria: ${$('i-ded').value}\nFondo: ${fondo}`);
});
$('f-con').addEventListener('submit', e => {
  e.preventDefault();
  abrir(`Hola, soy ${$('c-nombre').value}.\nTrabajo: ${$('c-tipo').value}\nCementerio: ${$('c-cem').value}\n${$('c-msg').value}`);
});
