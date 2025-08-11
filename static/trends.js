let trendChart = null;

document.addEventListener("DOMContentLoaded", function () {
    const loadBtn = document.getElementById('loadTrends');
    const subSelect = document.getElementById('subreddit');
    const chartCanvas = document.getElementById('trendChart');

    loadBtn.addEventListener('click', function () {
        const sub = subSelect.value;
        if (!sub) return;

        loadBtn.disabled = true;
        loadBtn.textContent = "Loading...";

        fetch(`/api/trends_data/${sub}`)
            .then(res => res.json())
            .then(data => {
                const ctx = chartCanvas.getContext('2d');

                // Destroy old chart to avoid duplicate graphs
                if (trendChart) {
                    trendChart.destroy();
                }

                trendChart = new Chart(ctx, {
                    type: 'line',
                    data: {
                        labels: data.dates,
                        datasets: [
                            {
                                label: 'Title Sentiment',
                                data: data.title_scores.map(s => parseFloat(s.toFixed(3))),
                                borderColor: '#36A2EB',
                                backgroundColor: 'rgba(54, 162, 235, 0.2)',
                                tension: 0.3,
                                fill: false
                            },
                            {
                                label: 'Comment Sentiment',
                                data: data.comment_scores.map(s => parseFloat(s.toFixed(3))),
                                borderColor: '#FF6384',
                                backgroundColor: 'rgba(255, 99, 132, 0.2)',
                                tension: 0.3,
                                fill: false
                            }
                        ]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            y: {
                                min: -1,
                                max: 1,
                                ticks: { stepSize: 0.2 },
                                title: {
                                    display: true,
                                    text: 'Sentiment Score'
                                }
                            },
                            x: {
                                title: {
                                    display: true,
                                    text: 'Date'
                                }
                            }
                        },
                        plugins: {
                            tooltip: {
                                callbacks: {
                                    label: (context) => `Sentiment: ${context.raw}`
                                }
                            }
                        }
                    }
                });
            })
            .catch(err => {
                console.error("Error loading trend data:", err);
                alert("Failed to load trend data. Try again later.");
            })
            .finally(() => {
                loadBtn.disabled = false;
                loadBtn.textContent = "Show Trends";
            });
    });
});
