/* Accessible Divisions dropdown for the shared Riva Strategies nav. */
(function () {
  'use strict';

  var dropdown = document.querySelector('.nav-dropdown');
  if (!dropdown) return;

  var toggle = dropdown.querySelector('.nav-dropdown-toggle');
  var menu = dropdown.querySelector('.nav-dropdown-menu');
  if (!toggle || !menu) return;

  function isOpen() {
    return toggle.getAttribute('aria-expanded') === 'true';
  }

  function setOpen(open) {
    toggle.setAttribute('aria-expanded', String(open));
    dropdown.classList.toggle('is-open', open);
    menu.hidden = !open;
  }

  function closeMenu() {
    if (isOpen()) setOpen(false);
  }

  toggle.addEventListener('click', function (event) {
    event.preventDefault();
    setOpen(!isOpen());
  });

  toggle.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowDown' || event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      setOpen(true);
      var first = menu.querySelector('a');
      if (first) first.focus();
    }
    if (event.key === 'Escape') {
      closeMenu();
    }
  });

  menu.addEventListener('keydown', function (event) {
    var links = Array.prototype.slice.call(menu.querySelectorAll('a'));
    var index = links.indexOf(document.activeElement);
    if (event.key === 'Escape') {
      event.preventDefault();
      closeMenu();
      toggle.focus();
    }
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      links[(index + 1) % links.length].focus();
    }
    if (event.key === 'ArrowUp') {
      event.preventDefault();
      links[(index - 1 + links.length) % links.length].focus();
    }
    if (event.key === 'Home') {
      event.preventDefault();
      links[0].focus();
    }
    if (event.key === 'End') {
      event.preventDefault();
      links[links.length - 1].focus();
    }
  });

  document.addEventListener('click', function (event) {
    if (!dropdown.contains(event.target)) closeMenu();
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && isOpen()) {
      closeMenu();
      toggle.focus();
    }
  });

  dropdown.addEventListener('focusout', function (event) {
    if (!dropdown.contains(event.relatedTarget)) closeMenu();
  });
})();
