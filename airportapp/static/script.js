async function display_search() {
    document.getElementById("searchdisp").classList.add("active");
    document.getElementById("bookingdisp").classList.remove("active");

    document.getElementById("content").innerHTML = "Loading...";
    document.getElementById("content").innerHTML = await fetch('airportapp/searchform').then(
        (response) => {
            return response.text();
        }
    );
    await populate_options();
}

function originchecked(){
    let selected="";
     let origins = document.getElementsByName("origin");
     for(let i = 0; i < origins.length; i++){
        if (origins[i].checked){
            selected = origins[i].value;
        }
     }
     let destinations = document.getElementsByName("destination");
     for(let j = 0; j < destinations.length; j++){
         if (selected === "NZNE"){
             destinations[j].disabled = destinations[j].value === selected;
         } else {
             destinations[j].disabled = destinations[j].value !== "NZNE";
         }
         if (destinations[j].checked && destinations[j].disabled){
             destinations[j].checked = false;
         }
     }
}

async function populate_options() {
    let airportsjson = await fetch('airportapp/airports').then(
        (response) => {
            return response.json();
        }
    );
    let codes = [];
    let airports = [];
    for (let airport in airportsjson){
        airports.push(airportsjson[airport]);
        codes.push("" + airport);
    }

    let options = "";
    let x = 0;
    for (let airport in airports){
        let id = 'origin-' + codes[x]
        options += "<input id='"+ id + "' type='radio' name='origin' value='" + codes[x] + "' onclick='originchecked()'>";
        options += airports[airport][0] += " (" + airports[airport][1] + ")";
        options += "</input><br>"
        x++;
    }
    x = 0;
    let destinations = ""
    for (let airport in airports){
        destinations += "<input id='destination-"+ codes[x] + "' type='radio' name='destination' value='" + codes[x] + "'>";
        destinations += airports[airport][0] += " (" + airports[airport][1] + ")";
        destinations += "</input><br>"
        x++;
    }
    console.log(options);


    document.getElementById("origin").innerHTML = options;
    document.getElementById("destination").innerHTML = destinations;
}

function display_booking() {
    document.getElementById("searchdisp").classList.remove("active");
    document.getElementById("bookingdisp").classList.add("active");
}