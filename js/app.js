// Accessible Modal Dialog & Form Handling
document.addEventListener("DOMContentLoaded", () => {
  const openModalButtons = document.querySelectorAll("[data-open-dialog]");
  const closeModalButtons = document.querySelectorAll("[data-close-dialog]");

  openModalButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const dialogId = btn.getAttribute("data-open-dialog");
      const dialog = document.getElementById(dialogId);
      if (dialog && typeof dialog.showModal === "function") {
        dialog.showModal();
      }
    });
  });

  closeModalButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const dialog = btn.closest("dialog");
      if (dialog) {
        dialog.close();
      }
    });
  });

  // Quick Task Modal Form on Overview Page
  const quickTaskForm = document.getElementById("quick-task-form");
  if (quickTaskForm) {
    quickTaskForm.addEventListener("submit", (event) => {
      event.preventDefault();
      if (!quickTaskForm.checkValidity()) {
        quickTaskForm.reportValidity();
        return;
      }
      const titleInput = document.getElementById("modal-task-title");
      const priorityInput = document.getElementById("modal-task-priority");
      const tbody = document.getElementById("operations-tbody");
      const liveRegion = document.getElementById("dashboard-status");

      if (tbody && titleInput && priorityInput) {
        const row = document.createElement("tr");
        const count = tbody.querySelectorAll("tr").length + 101;
        row.innerHTML = `
          <th scope="row">OPS-${count}</th>
          <td>${titleInput.value.trim()}</td>
          <td>${priorityInput.value}</td>
          <td><span class="badge badge-ok">Queued</span></td>
        `;
        tbody.appendChild(row);
      }

      if (liveRegion && titleInput) {
        liveRegion.textContent = `Added task: ${titleInput.value.trim()}`;
      }

      quickTaskForm.reset();
      const dialog = quickTaskForm.closest("dialog");
      if (dialog) dialog.close();
    });
  }

  // Enterprise Governance Form on Users & Settings Page
  const governanceForm = document.getElementById("governance-form");
  if (governanceForm) {
    governanceForm.addEventListener("submit", (event) => {
      event.preventDefault();
      if (!governanceForm.checkValidity()) {
        governanceForm.reportValidity();
        return;
      }
      const statusEl = document.getElementById("form-live-status");
      const fullName = document.getElementById("admin-name").value.trim();
      const role = document.getElementById("admin-role").value;
      if (statusEl) {
        statusEl.textContent = `Saved access profile for ${fullName} (${role}).`;
      }
      governanceForm.reset();
    });
  }
});
