// Tự động ẩn alert sau 3 giây
document.addEventListener("DOMContentLoaded", function () {
  const alerts = document.querySelectorAll(".alert");
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.classList.remove("show");
    }, 3000);
  });
});

// Xác nhận trước khi xóa sách
document.addEventListener("click", function (e) {
  if (e.target.matches("form button.btn-danger")) {
    if (!confirm("Bạn có chắc muốn xóa sách này?")) {
      e.preventDefault();
    }
  }
});
