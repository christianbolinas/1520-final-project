var timeout = 15000;
// TODO make this url make sense
window.setTimeout(poller, timeout);

function poller() {
    // window.location = "https://christianbolinas2.pythonanywhere.com/kitchen/";
    window.location = "/kitchen/";

    window.setTimeout(poller, timeout);
}
