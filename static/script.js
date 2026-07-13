const button = document.getElementById("weatherButton");
const cityInput = document.getElementById("cityInput");

button.addEventListener("click", function(){

   const city = cityInput.value;

   fetch("/weather", {
       method: "POST",
       headers: {
           "Content-Type": "application/json"
       },
       body: JSON.stringify({
           city: city
       })
   })
       .then(response => response.json())
       .then(data => {
           console.log(data)

           document.getElementById("weatherResult").innerHTML =
               ` 
               Temperature: ${data.temperature} Degrees F
               <br>
               Conditions: ${data.description}
               `;
       });
});