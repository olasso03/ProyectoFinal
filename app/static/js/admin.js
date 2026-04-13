const workshopForm = document.getElementById('workshopForm');
const adminTableBody = document.getElementById('adminTableBody');
const clearFormBtn = document.getElementById('clearFormBtn');
const adminAlertContainer = document.getElementById('adminAlertContainer');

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
  }
];

function showAdminAlert(message, type = 'success') {
  adminAlertContainer.innerHTML = `
    <div class="alert alert-${type} alert-dismissible fade show" role="alert">
      ${message}
      <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>
  `;
}

function renderAdminTable() {
  adminTableBody.innerHTML = '';

  if (workshops.length === 0) {
    adminTableBody.innerHTML = `
      <tr>
        <td colspan="7">No hay talleres registrados.</td>
      </tr>
    `;
    return;
  }

  workshops.forEach((workshop) => {
    adminTableBody.innerHTML += `
      <tr>
        <td>${workshop.name}</td>
        <td>${workshop.date}</td>
        <td>${workshop.time}</td>
        <td>${workshop.place}</td>
        <td>${workshop.activityType}</td>
        <td>${workshop.category}</td>
        <td>
          <button class="btn btn-warning btn-sm me-1" onclick="editWorkshop(${workshop.id})">Editar</button>
          <button class="btn btn-danger btn-sm" onclick="deleteWorkshop(${workshop.id})">Eliminar</button>
        </td>
      </tr>
    `;
  });
}

workshopForm.addEventListener('submit', function (e) {
  e.preventDefault();

  const editId = document.getElementById('editId').value;
  const workshopData = {
    id: editId ? Number(editId) : Date.now(),
    name: document.getElementById('name').value.trim(),
    description: document.getElementById('description').value.trim(),
    date: document.getElementById('date').value,
    time: document.getElementById('time').value,
    place: document.getElementById('place').value.trim(),
    category: document.getElementById('category').value,
    activityType: document.getElementById('activityType').value
  };

  if (editId) {
    workshops = workshops.map((w) => w.id === Number(editId) ? workshopData : w);
    showAdminAlert('Taller modificado correctamente.', 'warning');
    console.log('PUT /workshops/' + editId, workshopData);
  } else {
    workshops.push(workshopData);
    showAdminAlert('Taller registrado correctamente.', 'success');
    console.log('POST /workshops', workshopData);
  }

  renderAdminTable();
  resetForm();
});

function editWorkshop(id) {
  const workshop = workshops.find((w) => w.id === id);
  if (!workshop) return;

  document.getElementById('editId').value = workshop.id;
  document.getElementById('name').value = workshop.name;
  document.getElementById('description').value = workshop.description;
  document.getElementById('date').value = workshop.date;
  document.getElementById('time').value = workshop.time;
  document.getElementById('place').value = workshop.place;
  document.getElementById('category').value = workshop.category;
  document.getElementById('activityType').value = workshop.activityType;

  showAdminAlert('Estás editando un taller existente.', 'info');
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function deleteWorkshop(id) {
  const workshop = workshops.find((w) => w.id === id);
  if (!workshop) return;

  if (confirm(`¿Deseas cancelar/eliminar el taller "${workshop.name}"?`)) {
    workshops = workshops.filter((w) => w.id !== id);
    renderAdminTable();
    showAdminAlert('Taller eliminado correctamente.', 'danger');
    console.log('DELETE /workshops/' + id);
  }
}

function resetForm() {
  workshopForm.reset();
  document.getElementById('editId').value = '';
}

clearFormBtn.addEventListener('click', resetForm);

renderAdminTable();
