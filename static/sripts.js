document.addEventListener("DOMContentLoaded", function () {
    const form =document.getElementById('analyzeForm');
    if (form){
    form.addEventListener('submit', function(e) {
        document.getElementById('loading').style.display = 'block';
        e.preventDefault();
        setTimeout(() => e.target.submit(),50);
    });
    }
    if (typeof sentimentData !== 'undefined'){
        const titleAvg = sentimentData.average_title_sentiment.toFixed(3);
        const commentAvg = sentimentData.average_comment_sentiment.toFixed(3);
        const avgCtx = document.getElementById('avgSentimentChart').getContext('2d');

        new Chart(avgCtx, {
            type: 'bar',
            data: {
                labels: ['Titles', 'Comments'],
                datasets: [{
                    label: 'Average Sentiment',
                    data: [titleAvg, commentAvg],
                    backgroundColor: ['#36A2EB', '#FF6384'],
                    borderColor: ['#1E6FA0', '#C53356'],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                        min: -1,
                        max: 1,
                        ticks: {
                            stepSize: 0.2
                        }
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        callbacks: {
                            label: function (context) {
                                return `Sentiment: ${context.raw}`;
                            }
                        }
                    }
                }
            }
        });

        const titles = sentimentData.titles.map(t => t[0]);
        const scores = sentimentData.titles.map(t => t[1].toFixed(3));

        const titlesCtx = document.getElementById("titleSentimentsChart").getContext("2d");

        new Chart(titlesCtx, {
            type: "bar",
            data: {
                        labels: titles.map(title => title.length > 30 ? title.slice(0, 30) + '...' : title),
                datasets: [{
                    label: "Title Sentiment",
                    data: scores,
                    backgroundColor: "rgba(75, 192, 192, 0.7)"
                }]
            },
            options: {
                indexAxis: 'y', // horizontal bars
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    x: {
                        beginAtZero: true,
                        min: -1,
                        max: 1
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        callbacks: {
                            title: (context) => {
                        // Show full, untruncated title
                        return titles[context[0].dataIndex];
                        },

                            label: (context) => `Sentiment: ${context.raw}`
                        }
                    }
                }
            }
        });
    }

    });

