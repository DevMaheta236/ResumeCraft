
   // Filter Section JS
document.addEventListener("DOMContentLoaded", function () {

    const filterSelects = document.querySelectorAll(".filter-select");
    const filterForm = document.getElementById("filterForm");

    filterSelects.forEach(select => {
        select.addEventListener("change", () => {
            filterForm.submit();
        });
    });

});

//Education Form JS
document.addEventListener("DOMContentLoaded", function () {

  const enrolledCheckbox = document.getElementById("currently_enrolled");
  const monthField = document.getElementById("grad_month");
  const yearField = document.getElementById("grad_year");

  function toggleGraduationFields() {
    if (enrolledCheckbox.checked) {
      monthField.disabled = true;
      yearField.disabled = true;

      monthField.value = "";
      yearField.value = "";
    } else {
      monthField.disabled = false;
      yearField.disabled = false;
    }
  }

  enrolledCheckbox.addEventListener("change", toggleGraduationFields);

  // Run on page load (important for edit mode)
  toggleGraduationFields();
});

// Experience Form JS

document.addEventListener("DOMContentLoaded", function () {

  const currentlyWorkingCheckbox = document.getElementById("currently_working");
  const endMonthField = document.getElementById("end_month");
  const endYearField = document.getElementById("end_year");

  function toggleEndDateFields() {
    if (currentlyWorkingCheckbox.checked) {
      endMonthField.disabled = true;
      endYearField.disabled = true;

      // Clear values when disabled
      endMonthField.value = "";
      endYearField.value = "";
    } else {
      endMonthField.disabled = false;
      endYearField.disabled = false;
    }
  }

  // Run on checkbox change
  currentlyWorkingCheckbox.addEventListener("change", toggleEndDateFields);

  // Run on page load (IMPORTANT for edit experience)
  toggleEndDateFields();
});

//Alert-Box Dismiss JS
document.addEventListener("DOMContentLoaded", function () {
    setTimeout(function () {
      let alerts = document.querySelectorAll(".auto-dismiss");
      alerts.forEach(function(alert) {
        let bsAlert = new bootstrap.Alert(alert);
        bsAlert.close();
      });
    }, 2000);
  });


const loadingBox = document.querySelector(".loading-box");
const redirectUrl = loadingBox.dataset.redirectUrl;

    setTimeout(() => {
        document.getElementById("step1").classList.add("done");
        document.getElementById("step1").innerHTML = "✔";
    }, 1200);

    setTimeout(() => {
        document.getElementById("step2").classList.add("done");
        document.getElementById("step2").innerHTML = "✔";
    }, 1500);

    setTimeout(() => {
        document.getElementById("step3").classList.add("done");
        document.getElementById("step3").innerHTML = "✔";
    }, 1800);

    setTimeout(() => {
        document.getElementById("step4").classList.add("done");
        document.getElementById("step4").innerHTML = "✔";
    }, 2100);

    // Redirect after loading
   setTimeout(() => {
    window.location.href = redirectUrl;
}, 2800);
