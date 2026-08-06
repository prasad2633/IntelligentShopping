const sessionId = crypto.randomUUID();
console.log("Tracker Loaded");
function track(event,target,value=null){
    
    fetch("/event",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            session_id:sessionId,

            event,

            target,

            value,

            timestamp:Date.now()

        })

    });

}
document.querySelectorAll("button").forEach(button => {

    button.addEventListener("click", () => {

        track(
            "button_click",
            button.innerText
        );

    });

});
document.querySelectorAll("a").forEach(link => {

    link.addEventListener("click", () => {

        track(
            "link_click",
            link.innerText
        );

    });

});
let lastScroll = 0;

window.addEventListener("scroll", () => {

    const current = window.scrollY;

    if (Math.abs(current - lastScroll) > 100) {

        track(
            "scroll",
            "page",
            current
        );

        lastScroll = current;
    }

});

const startTime = Date.now();

window.addEventListener("beforeunload", () => {

    const timeSpent = Date.now() - startTime;

    track(
        "time_spent",
        "website",
        timeSpent
    );

});

let mouseTimer;

document.addEventListener("mousemove", (e) => {

    clearTimeout(mouseTimer);

    mouseTimer = setTimeout(() => {

        track(
            "mouse_move",
            "page",
            {
                x: e.clientX,
                y: e.clientY
            }
        );

    }, 500);

});
window.addEventListener("load", () => {

    track(
        "page_load",
        window.location.pathname
    );

});

const observer = new IntersectionObserver((entries) => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            track(
                "section_view",
                entry.target.id
            );

        }

    });

}, {
    threshold: 0.5
});

document.querySelectorAll("section").forEach(section => {
    observer.observe(section);
});

document.addEventListener("click", (e) => {

    const target = e.target.closest("[data-track]");

    if (!target) return;

    track(
        "click",
        target.dataset.track
    );

});