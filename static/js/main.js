(function ($) {
    "use strict";

    // Frontend demo account state. This is not production authentication.
    var sessionKey = "ccmLoggedInUser";
    var accountsKey = "ccmDemoAccounts";

    var readAccounts = function () {
        try {
            return JSON.parse(localStorage.getItem(accountsKey) || "[]");
        } catch (error) {
            return [];
        }
    };

    var updateAuthNavigation = function () {
        var loginLink = document.getElementById("loginNavLink");
        var userName = document.getElementById("loggedInUserName");
        var logoutButton = document.getElementById("logoutNavButton");
        if (!loginLink || !userName || !logoutButton) return;

        var session = null;
        try {
            session = JSON.parse(localStorage.getItem(sessionKey) || "null");
        } catch (error) {
            localStorage.removeItem(sessionKey);
        }

        if (session && session.name) {
            loginLink.hidden = true;
            loginLink.classList.add("d-none");
            userName.textContent = session.name;
            userName.hidden = false;
            userName.classList.remove("d-none");
            logoutButton.hidden = false;
            logoutButton.classList.remove("d-none");
        } else {
            loginLink.hidden = false;
            loginLink.classList.remove("d-none");
            userName.hidden = true;
            userName.classList.add("d-none");
            logoutButton.hidden = true;
            logoutButton.classList.add("d-none");
        }

        logoutButton.addEventListener("click", function () {
            localStorage.removeItem(sessionKey);
            window.location.href = "index.html";
        });
    };

    var showFormMessage = function (element, message, success) {
        if (!element) return;
        element.textContent = message;
        element.className = "alert " + (success ? "alert-success" : "alert-danger");
    };

    updateAuthNavigation();

    var loginForm = document.getElementById("loginForm");
    if (loginForm) {
        loginForm.addEventListener("submit", function (event) {
            event.preventDefault();
            var email = document.getElementById("loginEmail").value.trim().toLowerCase();
            var password = document.getElementById("loginPassword").value;
            var role = document.getElementById("loginRole").value;
            var message = document.getElementById("loginMessage");
            if (!email || !password) {
                showFormMessage(message, "Enter your email and password to continue.", false);
                return;
            }
            var account = readAccounts().find(function (savedAccount) {
                return savedAccount.email === email && savedAccount.role === role;
            });
            var displayName = account ? account.name : email.split("@")[0];
            localStorage.setItem(sessionKey, JSON.stringify({ name: displayName, email: email, role: role }));
            window.location.href = "index.html";
        });
    }

    var registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", function (event) {
            event.preventDefault();
            var name = document.getElementById("registerName").value.trim();
            var email = document.getElementById("registerEmail").value.trim().toLowerCase();
            var phone = document.getElementById("registerPhone").value.trim();
            var password = document.getElementById("registerPassword").value;
            var confirmPassword = document.getElementById("confirmPassword").value;
            var message = document.getElementById("registerMessage");

            if (password !== confirmPassword) {
                showFormMessage(message, "Passwords do not match. Please check both password fields.", false);
                return;
            }

            var accounts = readAccounts();
            if (accounts.some(function (account) { return account.email === email; })) {
                showFormMessage(message, "An account with this email already exists. Please log in instead.", false);
                return;
            }

            accounts.push({ name: name, email: email, phone: phone, role: "Customer" });
            localStorage.setItem(accountsKey, JSON.stringify(accounts));
            showFormMessage(message, "Your customer account has been created. Redirecting you to login…", true);
            registerForm.reset();
            window.setTimeout(function () { window.location.href = "login.html"; }, 1200);
        });
    }

    var trackingForm = document.getElementById("trackingForm");
    if (trackingForm) {
        var demoShipments = {
            CCM1001: { origin: "Mumbai, Maharashtra", destination: "Pune, Maharashtra", status: "In Transit", stage: 2, deliveryOffset: 2 },
            CCM1002: { origin: "Delhi", destination: "Jaipur, Rajasthan", status: "Delivered", stage: 4, deliveryOffset: -1 }
        };

        trackingForm.addEventListener("submit", function (event) {
            event.preventDefault();
            var trackingId = document.getElementById("trackingId").value.trim().toUpperCase();
            var shipment = demoShipments[trackingId];
            var errorMessage = document.getElementById("trackingError");
            var resultCard = document.getElementById("trackingResult");

            if (!shipment) {
                errorMessage.classList.remove("d-none");
                resultCard.classList.add("d-none");
                return;
            }

            errorMessage.classList.add("d-none");
            resultCard.classList.remove("d-none");
            document.getElementById("resultTrackingId").textContent = trackingId;
            document.getElementById("resultStatus").textContent = shipment.status;
            document.getElementById("resultStatus").className = "badge " + (shipment.status === "Delivered" ? "bg-success" : "bg-primary") + " p-2";
            document.getElementById("resultOrigin").textContent = shipment.origin;
            document.getElementById("resultDestination").textContent = shipment.destination;

            var deliveryDate = new Date();
            deliveryDate.setDate(deliveryDate.getDate() + shipment.deliveryOffset);
            document.getElementById("resultDelivery").textContent = deliveryDate.toLocaleDateString(undefined, { year: "numeric", month: "long", day: "numeric" });

            document.querySelectorAll("#trackingTimeline li").forEach(function (item, index) {
                var badge = item.querySelector(".badge");
                if (index < shipment.stage) {
                    badge.textContent = "Complete";
                    badge.className = "badge bg-success";
                } else if (index === shipment.stage) {
                    badge.textContent = "Current";
                    badge.className = "badge bg-primary";
                } else {
                    badge.textContent = "Pending";
                    badge.className = "badge bg-secondary";
                }
            });
        });
    }

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner();
    
    
    // Initiate the wowjs
    new WOW().init();


    // Sticky Navbar
    $(window).scroll(function () {
        if ($(this).scrollTop() > 300) {
            $('.sticky-top').css('top', '0px');
        } else {
            $('.sticky-top').css('top', '-100px');
        }
    });
    
    
    // Dropdown on mouse hover
    const $dropdown = $(".dropdown");
    const $dropdownToggle = $(".dropdown-toggle");
    const $dropdownMenu = $(".dropdown-menu");
    const showClass = "show";
    
    $(window).on("load resize", function() {
        if (this.matchMedia("(min-width: 992px)").matches) {
            $dropdown.hover(
            function() {
                const $this = $(this);
                $this.addClass(showClass);
                $this.find($dropdownToggle).attr("aria-expanded", "true");
                $this.find($dropdownMenu).addClass(showClass);
            },
            function() {
                const $this = $(this);
                $this.removeClass(showClass);
                $this.find($dropdownToggle).attr("aria-expanded", "false");
                $this.find($dropdownMenu).removeClass(showClass);
            }
            );
        } else {
            $dropdown.off("mouseenter mouseleave");
        }
    });
    
    
    // Back to top button
    $(window).scroll(function () {
        if ($(this).scrollTop() > 300) {
            $('.back-to-top').fadeIn('slow');
        } else {
            $('.back-to-top').fadeOut('slow');
        }
    });
    $('.back-to-top').click(function () {
        $('html, body').animate({scrollTop: 0}, 1500, 'easeInOutExpo');
        return false;
    });


    // Facts counter
    $('[data-toggle="counter-up"]').counterUp({
        delay: 10,
        time: 2000
    });


    // Header carousel
    $(".header-carousel").owlCarousel({
        autoplay: false,
        smartSpeed: 1500,
        items: 1,
        dots: false,
        loop: true,
        nav : true,
        navText : [
            '<i class="bi bi-chevron-left"></i>',
            '<i class="bi bi-chevron-right"></i>'
        ]
    });


    // Testimonials carousel
    $(".testimonial-carousel").owlCarousel({
        autoplay: false,
        smartSpeed: 1000,
        center: true,
        dots: true,
        loop: true,
        responsive: {
            0:{
                items:1
            },
            768:{
                items:2
            },
            992:{
                items:3
            }
        }
    });
    
})(jQuery);

