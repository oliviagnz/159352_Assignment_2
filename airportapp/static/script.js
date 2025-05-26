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

async function cancel(id){
    let request = JSON.stringify({bookingID: id});
    let resp = await fetch('airportapp/delete_booking', {method: 'POST', body: request}).then(
        (response) => {
            return response;
        }
    );
    console.log(resp);
    if(resp.ok){
        window.alert("Your booking of id " + id + " was successfully cancelled.");
        await viewbookings();
    } else {
        document.getElementById("my_bookings").innerHTML += "<p class='text-danger'>There was an error cancelling your booking, please try again.</p>";
    }
}

async function viewbookings(){
    let customerid = document.getElementById('customerid').value;
    let request = JSON.stringify({customerID: customerid});
    let bookings = [];
    let bookings_json = await fetch('airportapp/customer_bookings', {method: 'POST', body: request}).then(
        (response) => {
            return response.json();
        }
    );
    for (let booking in bookings_json){
        bookings.push(bookings_json[booking]);
    }
    let html_string = "";
    let count = 0;
    for (let booking in bookings){
        count += 1;
        let flight_details_JSON = await fetch('airportapp/flight_details', {method: 'POST', body: JSON.stringify({scheduleID: bookings[booking][1]})}).then(
            (response) => {
                return response.json();
            }
        );
        let flight_details = [];
        for(let x in flight_details_JSON){
            flight_details = flight_details_JSON[x];
        }
        let depairport = await fetch('airportapp/get_airport_by_code', {method: 'POST', body: JSON.stringify({code: flight_details[1]})}).then(
            (response) => {
                return response.json();
            }
        );
        let arrairport = await fetch('airportapp/get_airport_by_code', {method: 'POST', body: JSON.stringify({code: flight_details[2]})}).then(
            (response) => {
                return response.json();
            }
        );
        let depairportname = "";
        let arrairportname = "";
        for(let x in depairport){
            depairportname = depairport[x][1];
        }
        for(let x in arrairport){
            arrairportname = arrairport[x][1];
        }
        let d = new Date(flight_details[4]);
        let depdate = d.toDateString();
        let deptime = d.toTimeString();

        let a = new Date(flight_details[5]);
        let arrdate = a.toDateString();
        let arrtime = a.toTimeString();

        html_string += "<div class='bg-dark-subtle text-black'>";
        html_string += "<h2>Your Booking ID is " + bookings[booking][0] +"</h2>";
        html_string += "<p><b>Departure Details</b></p>";
        html_string += "<p>Departure Airport: " + depairportname + "</p>"
        html_string += "<p>Departure Date: " + depdate + "</p>";
        html_string += "<p>Departure Time: " + deptime + "</p>";
        html_string += "<p><b>Arrival Details</b></p>";
        html_string += "<p>Destination Airport: " + arrairportname + "</p>"
        html_string += "<p>Arrival Date: " + arrdate + "</p>";
        html_string += "<p>Arrival Time: " + arrtime + "</p>";
        html_string += "<p><b>Flight Details</b></p>";
        html_string += "<p>Flight duration: " + flight_details[6] + "</p>"
        html_string += "<p>Flight number: " + flight_details[3] + "</p>"
        html_string += "<p>Ticket price: $" + flight_details[8] + "</p>"
        html_string += "<button class='btn btn-primary' onclick='cancel(";
        html_string += bookings[booking][0];
        html_string += ")'>Cancel Booking</button><br><br>";
        html_string += "</div><br><br>";
    }
    document.getElementById("my_bookings").innerHTML = html_string;
    if (count === 0) {
        document.getElementById("my_bookings").innerHTML = "<p class='text-info'>No bookings were found for this user!</p>"
    }
}

async function invoice(booking_id, schedule_id){
    document.getElementById('content').innerHTML = await fetch('airportapp/display_invoice').then(
        (response) => {
            return response.text();
        }
    );
    let details = await fetch('airportapp/flight_details', {method: 'POST', body:JSON.stringify({scheduleID: schedule_id})}).then(
        (response) => {
            return response.json();
        }
    );
    let depdate;
    let arrdate;
    let price;
    let depairport;
    let arrairport;
    let departure_airport_name;
    let arrival_airport_name;
    for (let x in details){
        depdate = details[x][4];
        arrdate = details[x][5];
        price = details[x][8];
        depairport = details[x][1];
        arrairport = details[x][2];
    }
    let d = new Date(depdate);
    let ddate = d.toDateString();
    let dtime = d.toTimeString();
    let a = new Date(arrdate);
    let adate = a.toDateString();
    let atime = a.toTimeString();
    let request = JSON.stringify({code: depairport});
    let departportjson =  await fetch('airportapp/get_airport_by_code', {method: "POST", body: request}).then(
        (response) => {
            return response.json();
        }
    );
    for (let x in departportjson){
        departure_airport_name = departportjson[x][1]
    }
    request = JSON.stringify({code: arrairport});
    let arrivalportjson =  await fetch('airportapp/get_airport_by_code', {method: "POST", body: request}).then(
        (response) => {
            return response.json();
        }
    );
    for (let x in arrivalportjson){
        arrival_airport_name = arrivalportjson[x][1]
    }
    document.getElementById('bookingid').innerHTML = booking_id;
    document.getElementById('departuredate').innerHTML = ddate + " " + dtime;
    document.getElementById('arrivaldate').innerHTML = adate + " " + atime;
    document.getElementById('depairportname').innerHTML = departure_airport_name;
    document.getElementById('arrairportname').innerHTML = arrival_airport_name;
    document.getElementById('price').innerHTML += price;
}

async function book(flight_id){
    let customer_id = document.getElementById('custid').value;
    let bookings_json = await fetch('airportapp/num_bookings').then(
        (response) => {
            return response.json();
        }
    );
    let booking_id = bookings_json.id;
    let booking_object = {
        bookingID: booking_id,
        customerID: customer_id,
        scheduleID: flight_id
    };
    let request = JSON.stringify(booking_object);
    let resp = await fetch('airportapp/book', {method: "POST", body: request}).then(
        (response) => {
            return response;
        }
    );
    if(!resp.ok){
        document.getElementById('content').innerHTML += "<p class='text-danger'>There was an issue creating your booking, make sure your customer ID is correct.</p>";

    } else{
        await invoice(booking_id, flight_id);
    }
}

async function booking_page(id){
    document.getElementById('content').innerHTML = await fetch('airportapp/booking_page').then(
        (response) => {
            return response.text();
        }
    );
    document.getElementById('content').innerHTML += "<button class='btn btn-primary' onClick=\'book(" + id + ")\'>Confirm</button>\n";
}

async function display_results(results) {
    let x = 0;
    for (let result in results) {
        x += 1;
    }
    if (x === 0){
        document.getElementById("content").innerHTML = "<p class='text-danger'>No results found!</p>";
        document.getElementById("content").innerHTML += "<button class='btn btn-primary' onclick='display_search()'>Back to Search</button>";
        return;
    }
    document.getElementById("content").innerHTML = await fetch('airportapp/search_results').then(
        (response) => {
            return response.text();
        }
    );
    let ids = [];
    let flights = [];
    for(let result in results){
        ids.push("" + result);
        flights.push(results[result]);
    }
    document.getElementById('results').innerHTML = "Loading...";
    let results_html = "";
    for(let i = 0; i < flights.length; i++){
        let req = JSON.stringify({scheduleID: ids[i]});
        let available_seats = await fetch('seats_available', {method: "POST", body: req}).then(
            (response) => {
                return response.json();
            }
        );
        let departurejson = await fetch('airportapp/get_airport_by_code', {method: "POST", body: JSON.stringify({code: flights[i][0]})}).then(
            (response) => {
                return response.json();
            }
        );
        let arrivaljson = await fetch('airportapp/get_airport_by_code', {method: "POST", body: JSON.stringify({code: flights[i][1]})}).then(
            (response) => {
                return response.json();
            }
        );
        let depregion = "";
        let arrregion = "";
        for (x in departurejson){
            depregion = departurejson[x][2];
        }
        for (x in arrivaljson){
            arrregion = arrivaljson[x][2];
        }

        let d = new Date(flights[i][3]);
        let depdate = d.toDateString();
        let deptime = d.toTimeString();
        let a = new Date(flights[i][4]);
        let arrdate = (a).toDateString();
        let arrtime = a.toTimeString();
        results_html += "<div  class='bg-dark-subtle text-black' id='" + ids[i] + "'>";
        results_html += "<h2>"
        results_html += "From: " + depregion + " to: " + arrregion;
        results_html += "</h2>"
        results_html += "<p>";
        results_html += "<br>";
        results_html += "Flight number: " + flights[i][2];
        results_html += "<br>";
        results_html += "Departure Date: " + depdate + " (" + deptime + ")";
        results_html += "<br>";
        results_html += "Arrival Date: " + arrdate + " (" + arrtime + ")";
        results_html += "<br>";
        results_html += "Flight Duration: " + flights[i][5];
        results_html += "<br>";
        results_html += "Seats available: " + available_seats['available'] + " / " + flights[i][6];
        results_html += "<br>";
        results_html += "Price: $" + flights[i][7];
        results_html += "</p>";
        results_html += "<button class='btn btn-primary' "
        if (available_seats['available'] <= 0){
            results_html += "disabled=true>No Available Seats</button>";
        } else{
            results_html += "onclick='booking_page(";
            results_html += '"' + ids[i] + '"';
            results_html += ")'>Book</button><br><br>";
        }
        results_html += "</div><br><br>";

    }
    document.getElementById('results').innerHTML = results_html;

}

async function submit_search(){
    let form = document.getElementById("form");
    function handleForm(event) { event.preventDefault(); }
    form.addEventListener('submit', handleForm);
    let start_date = document.getElementById("startdate").value;
    let end_date = document.getElementById("enddate").value;
    let origin = "";
    let destination = "";
     let origins = document.getElementsByName("origin");
     for(let i = 0; i < origins.length; i++){
        if (origins[i].checked){
            origin = origins[i].value;
        }
     }
     let destinations = document.getElementsByName("destination");
     for(let j = 0; j < destinations.length; j++){
         if (destinations[j].checked){
            destination = destinations[j].value;
        }
     }
     let request = '/airportapp/search?start_date=' + start_date + '&end_date=' + end_date + '&origin=' + origin + '&destination=' + destination;
     let results = await fetch(request).then(
         (response) => {
             return response.json();
         }
     );
     await display_results(results);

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
        options += "<input class='form-check-input' id='"+ id + "' type='radio' name='origin' value='" + codes[x] + "'  onclick='originchecked()'>";
        options += airports[airport][0] += " (" + airports[airport][1] + ")";
        options += "</input><br>"
        x++;
    }
    x = 0;
    let destinations = ""
    for (let airport in airports){
        destinations += "<input class='form-check-input' id='destination-"+ codes[x] + "' type='radio' name='destination' value='" + codes[x] + "' required>";
        destinations += airports[airport][0] += " (" + airports[airport][1] + ")";
        destinations += "</input><br>"
        x++;
    }
    console.log(options);


    document.getElementById("origin").innerHTML = options;
    document.getElementById("destination").innerHTML = destinations;
}

async function display_booking() {
    document.getElementById("searchdisp").classList.remove("active");
    document.getElementById("bookingdisp").classList.add("active");
    document.getElementById('content').innerHTML = await fetch('airportapp/details_page').then(
        (response) => {
            return response.text();
        }
    );
}