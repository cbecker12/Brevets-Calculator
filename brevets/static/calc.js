
  var TIME_CALC_URL = "/_calc_times";

  // Pass calctimes a <td> element containing the data for a control.
  // It extracts the distance and calls the server to get times to
  // fill in open and close times in a human-readable format.
  // (If we want to also keep the ISO-formatted times, we'll need to
  // stash them in hidden fields.) 
  function calc_times(control) {
    var km = control.find("input[name='km']").val();
    var begin_date = $("input[name='begin_date'").val();
    var begin_time = $("input[name='begin_time'").val();
    var distance = $("select[name='distance'").val();
    var open_time_field = control.find("input[name='open']");
    var close_time_field = control.find("input[name='close']");
    console.log("calc_times called")
    $.getJSON(TIME_CALC_URL, { dist_km: km, begin_date: begin_date, begin_time: begin_time, distance: distance }, 
      function(data) {
        console.log("Got a response: " + JSON.stringify(data));
        const response = data.result;
        if (response.error) {
          alert(response.error);
            return;
        }
        // Use UTC timezone
        open_time_field.val( moment(response.open).utc().format("ddd M/D H:mm"));
        close_time_field.val( moment(response.close).utc().format("ddd M/D H:mm"));
       } // end of handler function
     );// End of getJSON
    }

  $(document).ready(function(){
   // Do the following when the page is finished loading
   
      function gatherTableData() {
		let data = [];
		$(".control").each(function () {
		  let miles = $(this).find("input[name='miles']").val();
		  let km = $(this).find("input[name='km']").val();
		  let location = $(this).find("input[name='location']").val();
		  let open = $(this).find("input[name='open']").val();
		  let close = $(this).find("input[name='close']").val();

		  if (miles && km && open && close) {
			data.push({ miles, km, location, open, close });
		  }
		});
		return data;
	  }
	  
	  // Handle Submit button click
	  $("#submit-btn").click(function () {
		console.log("Submit clicked"); 
		let controleTimes = gatherTableData();
		if (controleTimes.length === 0) {
		  alert("No data to submit.");
		  return;
		}
		$.ajax({
		  url: "/submit",
		  method: "POST",
		  contentType: "application/json",
		  data: JSON.stringify({ controle_times: controleTimes }),
		  success: function (response) {
			alert(response.message || "Data submitted successfully!");
		  },
		  error: function (xhr) {
			alert(`Error: ${xhr.responseJSON.error || "Unknown error occurred."}`);
		  },
		});
	  });

	  // Handle Display button click
	  $("#display-btn").click(function () {
		console.log("Display clicked");
		$.ajax({
		  url: "/display",
		  method: "GET",
		  success: function (response) {
			console.log("Display data received:", response); 
			//let formattedData = JSON.stringify(response, null, 4); 
			//$("#display-area").val(JSON.stringify(response, null, 2));
			let formattedText = "";
            response.forEach((entry, index) => {
                formattedText += `ENTRY ${index + 1}:\n`;
                formattedText += `${entry.miles} miles / ${entry.km} km at location: ${entry.location || "N/A"}\n`;
                formattedText += `Open: ${entry.open}\n`;
                formattedText += `Close: ${entry.close}\n\n`;
            });
			$("#display-area").val(formattedText);
		  },
		  error: function (xhr) {
			alert(`Error: ${xhr.responseJSON.error || "Unknown error occurred."}`);
		  },
		});
	  });

      $('input[name="miles"]').change(
         function() {
             var miles = parseFloat($(this).val());
             var km = (1.609344 * miles).toFixed(1) ;
             console.log("Converted " + miles + " miles to " + km + " kilometers");
             var control_entry = $(this).parents(".control")
             var target = control_entry.find("input[name='km']");
             target.val( km );
             // Then calculate times for this entry
             calc_times(control_entry);
          });

      $('input[name="km"]').change(
         function() {
             var km = parseFloat($(this).val());
             var miles = (0.621371 * km).toFixed(1);
             console.log("Converted " + km + " km to " + miles + " miles");
             var control_entry = $(this).parents(".control")
             var target = control_entry.find("input[name='miles']");
             target.val( miles );
             // Then calculate times for this entry
             calc_times(control_entry);
          });

     });   // end of what we do on document ready
