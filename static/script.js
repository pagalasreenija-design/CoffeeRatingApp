function searchCoffee(){

    let input = document.getElementById("searchInput").value.toLowerCase();

    let cards = document.querySelectorAll(".card");

    cards.forEach(card=>{

        let name = card.querySelector("h2").innerText.toLowerCase();

        if(name.includes(input)){
            card.style.display="block";
        }else{
            card.style.display="none";
        }

    });

}
const ctx = document.getElementById("voteChart");

new Chart(ctx, {
    type: "pie",
    data: {
        labels: coffeeNames,
        datasets: [{
            label: "Coffee Votes",
            data: coffeeVotes,
            backgroundColor: [
                "#6F4E37",
                "#C19A6B",
                "#8B4513",
                "#A0522D",
                "#D2B48C",
                "#CD853F",
                "#B8860B"
            ]
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: "bottom"
            }
        }
    }
});