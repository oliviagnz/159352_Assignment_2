async function display_search() {
    document.getElementById("searchdisp").classList.add("active");
    document.getElementById("bookingdisp").classList.remove("active");

    document.getElementById("content").innerHTML = "Loading...";
    document.getElementById("content").innerHTML = await fetch('airportapp/searchform').then(
        (response) => {
            return response.text();
        }
    );
}

function display_booking() {
    document.getElementById("searchdisp").classList.remove("active");
    document.getElementById("bookingdisp").classList.add("active");
}