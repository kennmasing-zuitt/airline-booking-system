/*
 * Hiraya colour-mode switch: System (follow the device) / Light / Dark.
 * The saved choice is applied before the first paint by the inline script in each page's <head>;
 * this file handles the switch itself. Light/Dark is stored in localStorage and set as
 * data-theme on <html>; System removes both. The switch's selected look comes from CSS
 * (html[data-theme]), so it is right from the first paint; this keeps aria-checked in sync.
 */
(function () {
    var KEY = "hiraya-theme";
    var root = document.documentElement;
    var group = document.querySelector(".theme-switch");
    if (!group) return;
    var radios = Array.prototype.slice.call(group.querySelectorAll('[role="radio"]'));

    function current() {
        return root.getAttribute("data-theme") || "system";
    }

    function sync() {
        var mode = current();
        radios.forEach(function (radio) {
            var on = radio.getAttribute("data-theme-value") === mode;
            radio.setAttribute("aria-checked", on ? "true" : "false");
            radio.tabIndex = on ? 0 : -1;
        });
    }

    function apply(mode) {
        if (mode === "light" || mode === "dark") root.setAttribute("data-theme", mode);
        else root.removeAttribute("data-theme");
        sync();
    }

    function choose(mode) {
        apply(mode);
        try {
            if (mode === "light" || mode === "dark") localStorage.setItem(KEY, mode);
            else localStorage.removeItem(KEY);
        } catch (e) {
            /* storage blocked: the choice still applies to this page */
        }
    }

    radios.forEach(function (radio, i) {
        radio.addEventListener("click", function () {
            choose(radio.getAttribute("data-theme-value"));
        });
        radio.addEventListener("keydown", function (event) {
            var next;
            if (event.key === "ArrowRight" || event.key === "ArrowDown") next = (i + 1) % radios.length;
            else if (event.key === "ArrowLeft" || event.key === "ArrowUp") next = (i - 1 + radios.length) % radios.length;
            else if (event.key === "Home") next = 0;
            else if (event.key === "End") next = radios.length - 1;
            else return;
            event.preventDefault();
            choose(radios[next].getAttribute("data-theme-value"));
            radios[next].focus();
        });
    });

    /* another tab changed the mode: follow it */
    window.addEventListener("storage", function (event) {
        if (event.key === KEY) apply(event.newValue);
    });

    /* back/forward cache: the choice may have changed on another page */
    window.addEventListener("pageshow", function (event) {
        if (!event.persisted) return;
        try {
            apply(localStorage.getItem(KEY));
        } catch (e) {
            /* storage blocked: keep the page as it is */
        }
    });

    sync();
})();
