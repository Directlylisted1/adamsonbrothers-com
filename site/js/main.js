/* Adamson Brothers — motion & interaction */
(function () {
  "use strict";

  /* Scroll progress bar */
  var bar = document.querySelector(".scroll-progress");
  if (bar) {
    var onScroll = function () {
      var h = document.documentElement;
      var max = h.scrollHeight - h.clientHeight;
      bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Reveal on scroll */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );
    document.querySelectorAll(".reveal, .reveal-stagger").forEach(function (el) {
      io.observe(el);
    });
  } else {
    document.querySelectorAll(".reveal, .reveal-stagger").forEach(function (el) {
      el.classList.add("in");
    });
  }

  /* Mobile nav toggle */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", nav.classList.contains("open") ? "true" : "false");
    });
  }

  /* Paths slider: arrows + pointer drag */
  var slider = document.getElementById("paths-slider");
  if (slider) {
    var step = function () {
      var card = slider.querySelector(".card");
      return card ? card.getBoundingClientRect().width + 20 : 320;
    };
    document.querySelectorAll(".slider-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        slider.scrollBy({ left: step() * parseInt(btn.dataset.slide, 10), behavior: "smooth" });
      });
    });
    var down = false, startX = 0, startLeft = 0, moved = false;
    slider.addEventListener("pointerdown", function (e) {
      down = true; moved = false;
      startX = e.clientX; startLeft = slider.scrollLeft;
      slider.classList.add("dragging");
      slider.setPointerCapture(e.pointerId);
    });
    slider.addEventListener("pointermove", function (e) {
      if (!down) return;
      var dx = e.clientX - startX;
      if (Math.abs(dx) > 6) moved = true;
      slider.scrollLeft = startLeft - dx;
    });
    var up = function () { down = false; slider.classList.remove("dragging"); };
    slider.addEventListener("pointerup", up);
    slider.addEventListener("pointercancel", up);
    slider.addEventListener("click", function (e) {
      if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; }
    }, true);
  }

  /* Contact form — static site: compose the inquiry as an email draft */
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector('[name="ab_website"]').value) return; /* honeypot */
      var v = function (n) { return (form.querySelector('[name="' + n + '"]') || {}).value || ""; };
      var subject = "Adamson Brothers inquiry — " + (v("ab_first") + " " + v("ab_last")).trim();
      var body =
        "Name: " + v("ab_first") + " " + v("ab_last") +
        "\nCompany: " + v("ab_company") +
        "\nEmail: " + v("ab_email") +
        "\nPhone: " + v("ab_phone") +
        "\n\nMessage:\n" + v("ab_message") +
        "\n\n— Sent from https://adamsonbrothers.com/contact/";
      window.location.href =
        "mailto:info@directlylisted.com?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
      var note = document.getElementById("form-note");
      if (note) note.style.display = "block";
    });
  }
})();
