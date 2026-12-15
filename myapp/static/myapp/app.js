const searchInput = document.getElementById('studentSearch');
if (searchInput) {
  searchInput.addEventListener('input', function () {
    const query = this.value.toLowerCase().trim();
    document.querySelectorAll('#studentTable tbody tr').forEach(function (row) {
      row.style.display = row.innerText.toLowerCase().includes(query) ? '' : 'none';
    });
  });
}
