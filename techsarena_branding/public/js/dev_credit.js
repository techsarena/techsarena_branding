// Renders the fixed "Developed by Techs Arena" credit on the login page
// (footer under the card) and inside the desk (a small footer badge).
(function () {
	var VENDOR = {
		name: "Techs Arena",
		logo: "/assets/techsarena_branding/images/techs_arena_mark.png",
		show: 1,
	};

	function html(c) {
		return (
			'Developed by <img src="' + c.logo + '" alt="' + c.name +
			'" style="height:16px;vertical-align:middle;margin:0 4px"/><b>' + c.name + "</b>"
		);
	}

	function addLogin() {
		if (location.pathname.replace(/\/$/, "") !== "/login") return;
		if (document.getElementById("ta-dev-credit-login")) return;
		var host = document.querySelector(".page-card") ||
			document.querySelector(".login-content") || document.body;
		var d = document.createElement("div");
		d.id = "ta-dev-credit-login";
		d.className = "ta-dev-credit-login";
		d.innerHTML = html(VENDOR);
		host.appendChild(d);
	}

	function addDesk() {
		if (!location.pathname.replace(/\/$/, "").startsWith("/app")) return;
		var c = (window.frappe && frappe.boot && frappe.boot.ta_dev_credit) || VENDOR;
		if (!c.show) return;
		if (document.getElementById("ta-dev-credit-desk")) return;
		var d = document.createElement("div");
		d.id = "ta-dev-credit-desk";
		d.className = "ta-dev-credit-desk";
		d.innerHTML = html(c);
		document.body.appendChild(d);
	}

	function run() { try { addLogin(); addDesk(); } catch (e) {} }
	if (document.readyState !== "loading") run();
	document.addEventListener("DOMContentLoaded", run);
	setTimeout(run, 1500);
	setTimeout(run, 4000);
})();
