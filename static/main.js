async function enviarFormulario(event) {
    event.preventDefault();

    // Ocultar formulario y resultado
    document.getElementById('clienteForm').style.display = 'none';
    document.getElementById('resultado').style.display = 'none';

    // Mostrar animación de carga
    const loading = document.getElementById('loading');
    loading.style.display = 'block';

    const cliente = {
        edad: parseInt(document.getElementById('edad').value),
        ingresos_anuales: parseFloat(document.getElementById('ingresos').value),
        deuda_actual: parseFloat(document.getElementById('deuda').value),
        historial_impagos: parseInt(document.getElementById('impagos').value),
        tipo_empleo: document.getElementById('empleo').value,
        estado_civil: document.getElementById('civil').value,
        vivienda: document.getElementById('vivienda').value
    };

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(cliente)
        });

        const data = await response.json();

        // Ocultar animación
        loading.style.display = 'none';

        // Mostrar resultado
        const resultadoDiv = document.getElementById('resultado');
        resultadoDiv.style.display = 'block';
        document.getElementById('textoRiesgo').innerText = `${data.riesgo} (${(data.probabilidad*100).toFixed(2)}%)`;

        // Colores según riesgo
        let color = data.riesgo === 'Riesgo ALTO' ? '#e74c3c' :
                    data.riesgo === 'Riesgo MEDIO' ? '#f1c40f' : '#2ecc71';

        // Crear o actualizar gráfico
        if (window.grafico) {
            window.grafico.data.datasets[0].data = [data.probabilidad*100, 100 - data.probabilidad*100];
            window.grafico.data.datasets[0].backgroundColor = [color, '#ddd'];
            window.grafico.update();
        } else {
            const ctx = document.getElementById('graficoRiesgo').getContext('2d');
            window.grafico = new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: ['Riesgo', 'Seguro'],
                    datasets: [{
                        data: [data.probabilidad*100, 100 - data.probabilidad*100],
                        backgroundColor: [color, '#ddd'],
                        borderWidth: 2
                    }]
                },
                options: {
                    cutout: '70%',
                    animation: { animateScale: true },
                    plugins: {
                        legend: { display: true, position: 'bottom' }
                    }
                }
            });
        }
    } catch (error) {
        loading.style.display = 'none';
        alert("Error al predecir: " + error.message);
        document.getElementById('clienteForm').style.display = 'block';
    }
}

// Asociar la función al submit del formulario
document.getElementById('clienteForm').addEventListener('submit', enviarFormulario);

document.getElementById('volverFormulario').addEventListener('click', () => {
    // Ocultar resultado
    document.getElementById('resultado').style.display = 'none';
    // Mostrar formulario
    document.getElementById('clienteForm').style.display = 'block';
    // Limpiar campos del formulario
    document.getElementById('clienteForm').reset();
});