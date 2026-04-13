const workshopsContainer = document.getElementById('workshopsContainer');
const searchInput = document.getElementById('searchInput');
const registerForm = document.getElementById('registerForm');
const alertContainer = document.getElementById('alertContainer');

let workshops = [
  {
    id: 1,
    name: 'Introducción a Python',
    description: 'Aprende los fundamentos de Python para automatización y desarrollo de scripts.',
    date: '2026-04-20',
    time: '09:00',
    place: 'Laboratorio A',
    category: 'Tecnología',
    activityType: 'Curso técnico'
  },
  {
    id: 2,
    name: 'Emprendimiento Digital',
    description: 'Conoce herramientas y estrategias para iniciar un negocio digital.',
    date: '2026-04-22',
    time: '14:00',
    place: 'Salón 3',
    category: 'Emprendimiento',
    activityType: 'Programa de actualización'
  },
  {
    id: 3,
    name: 'Comunicación Efectiva',
    description: 'Mejora tus habilidades de expresión oral y trabajo en equipo.',
    date: '2026-04-25',
    time: '10:30',
    place: 'Auditorio',
    category: 'Habilidades blandas',
    activityType: 'Capacitación práctica'
  }
];

function showAlert(message, type = 'success') {
  alertContainer.innerHTML = `
    <div class="alert alert-${type} alert-dismissible fade show" role="alert">
      ${message}
      <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>
  `;
}

function renderWorkshops(data) {
  workshopsContainer.innerHTML = '';

  if (data.length === 0) {
    workshopsContainer.innerHTML = `
      <div class="col-12">
        <div class="alert alert-warning text-center">No se encontraron talleres con ese criterio de búsqueda.</div>
      </div>
    `;
    return;
  }

  data.forEach((workshop) => {
    workshopsContainer.innerHTML += `
      <div class="col-md-6 col-lg-4 mb-4">
        <div class="card card-workshop h-100 shadow-sm border-0">
          <div class="card-body d-flex flex-column">
            <div class="d-flex justify-content-between align-items-start gap-2 mb-2">
              <h5 class="card-title fw-bold mb-0">${workshop.name}</h5>
              <span class="badge bg-primary badge-soft">${workshop.category}</span>
            </div>
            <p class="text-muted">${workshop.description}</p>
            <div class="workshop-meta mb-3">
              <p class="mb-1"><strong>Fecha:</strong> ${workshop.date}</p>
              <p class="mb-1"><strong>Hora:</strong> ${workshop.time}</p>
              <p class="mb-1"><strong>Lugar:</strong> ${workshop.place}</p>
              <p class="mb-0"><strong>Tipo de actividad:</strong> ${workshop.activityType}</p>
            </div>
            <button class="btn btn-success mt-auto" onclick="openRegisterModal(${workshop.id})">Registrarse</button>
          </div>
        </div>
      </div>
    `;
  });
}

function openRegisterModal(id) {
  const workshop = workshops.find((w) => w.id === id);
  if (!workshop) return;

  document.getElementById('workshopId').value = workshop.id;
  document.getElementById('selectedWorkshopName').value = workshop.name;

  const modal = new bootstrap.Modal(document.getElementById('registerModal'));
  modal.show();
}

registerForm.addEventListener('submit', function (e) {
  e.preventDefault();

  const workshopId = document.getElementById('workshopId').value;
  const studentName = document.getElementById('studentName').value.trim();
  const studentEmail = document.getElementById('studentEmail').value.trim();
  const studentCareer = document.getElementById('studentCareer').value.trim();
  const workshop = workshops.find((w) => w.id === Number(workshopId));

  if (!workshop) {
    showAlert('No se encontró el taller seleccionado.', 'danger');
    return;
  }

  showAlert(`El estudiante <strong>${studentName}</strong> fue inscrito correctamente en el taller <strong>${workshop.name}</strong>.`, 'success');

  console.log('POST /workshops/' + workshopId + '/register', {
    name: studentName,
    email: studentEmail,
    career: studentCareer
  });

  registerForm.reset();
  bootstrap.Modal.getInstance(document.getElementById('registerModal')).hide();
});

searchInput.addEventListener('input', function () {
  const text = this.value.toLowerCase();
  const filtered = workshops.filter((w) =>
    w.name.toLowerCase().includes(text) ||
    w.category.toLowerCase().includes(text) ||
    w.place.toLowerCase().includes(text) ||
    w.activityType.toLowerCase().includes(text)
  );
  renderWorkshops(filtered);
});

renderWorkshops(workshops);
