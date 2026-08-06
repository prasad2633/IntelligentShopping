// ================================
// Session
// ================================

const sessionId =
    sessionStorage.getItem("session_id");

if(!sessionId){

    window.location="/login";

}

console.log("Tracker Loaded");

const API_URL = "/event";

// ================================
// Send Event
// ================================

function track(event, target, value = null) {

    fetch(API_URL, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            session_id: sessionId,

            event,

            target,

            value,

            timestamp: Date.now()

        })

    }).catch(err => console.error(err));

}

// ================================
// Page Load
// ================================

window.addEventListener("load", () => {

    track(
        "page_load",
        window.location.pathname
    );

});

// ================================
// Click Tracking
// ================================

document.addEventListener("click", (e) => {

    const element = e.target.closest("button, a");

    if (!element) return;

    const target =

        element.dataset.track ||

        element.id ||

        element.innerText.trim() ||

        "unknown";

    track(
        "click",
        target
    );

});

// ================================
// Scroll Depth
// ================================

const milestones = [25, 50, 75, 100];

const reached = new Set();

window.addEventListener("scroll", () => {

    const scrollDepth =

        ((window.scrollY + window.innerHeight) /

            document.documentElement.scrollHeight) * 100;

    milestones.forEach(mark => {

        if (

            scrollDepth >= mark &&

            !reached.has(mark)

        ) {

            reached.add(mark);

            track(
                "scroll_depth",
                `${mark}%`
            );

        }

    });

});

// ================================
// Section Tracking
// ================================

const viewedSections = new Set();

const observer = new IntersectionObserver(

    entries => {

        entries.forEach(entry => {

            if (

                entry.isIntersecting &&

                entry.target.id &&

                !viewedSections.has(entry.target.id)

            ) {

                viewedSections.add(entry.target.id);

                track(
                    "section_view",
                    entry.target.id
                );

            }

        });

    },

    {
        threshold: 0.5
    }

);

document.querySelectorAll("section").forEach(section => {

    if (section.id) {

        observer.observe(section);

    }

});

// ================================
// Mouse Tracking
// ================================

let lastMouse = 0;

document.addEventListener("mousemove", e => {

    const now = Date.now();

    if (now - lastMouse < 1000) return;

    lastMouse = now;

    track(
        "mouse_move",
        "page",
        {

            x: e.clientX,

            y: e.clientY

        }
    );

});

// ================================
// Time Spent
// ================================

const pageStart = Date.now();

document.addEventListener("visibilitychange", () => {

    if (document.visibilityState === "hidden") {

        track(

            "time_spent",

            "website",

            Date.now() - pageStart

        );

    }

});

// ================================
// Rage Click Detection
// ================================

let lastClickTime = 0;

let lastTarget = "";

let clickCount = 0;

document.addEventListener("click", e => {

    const element = e.target.closest("button, a");

    if (!element) return;

    const target =

        element.dataset.track ||

        element.innerText.trim();

    const now = Date.now();

    if (

        target === lastTarget &&

        now - lastClickTime < 600

    ) {

        clickCount++;

    } else {

        clickCount = 1;

    }

    if (clickCount >= 3) {

        track(
            "rage_click",
            target
        );

        clickCount = 0;

    }

    lastTarget = target;

    lastClickTime = now;

});