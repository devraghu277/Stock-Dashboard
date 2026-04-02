let chart;

async function loadData() {
    let symbol = document.getElementById("company").value;

    let response = await fetch(`http://127.0.0.1:8000/data/${symbol}`);
    let data = await response.json();

    let labels = data.map(d => d.Date);
    let prices = data.map(d => d.Close);

    if (chart) {
        chart.destroy();
    }

    chart = new Chart(document.getElementById("chart"), {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: symbol + " Price",
                data: prices,
                borderWidth: 2
            }]
        }
    });
}