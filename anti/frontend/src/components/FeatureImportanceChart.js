import React from 'react';
import { Bar } from 'react-chartjs-2';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

const FeatureImportanceChart = ({ data }) => {
    if (!data || Object.keys(data).length === 0) {
        return <div>No feature importance data available</div>;
    }

    const chartData = {
        labels: Object.keys(data),
        datasets: [
            {
                label: 'Feature Importance',
                data: Object.values(data),
                backgroundColor: 'rgba(75, 192, 192, 0.6)',
                borderColor: 'rgba(75, 192, 192, 1)',
                borderWidth: 1,
            },
        ],
    };

    const options = {
        responsive: true,
        plugins: {
            legend: {
                position: 'top',
            },
            title: {
                display: true,
                text: 'Feature Importance Scores',
            },
        },
    };

    return <Bar data={chartData} options={options} />;
};

export default FeatureImportanceChart;