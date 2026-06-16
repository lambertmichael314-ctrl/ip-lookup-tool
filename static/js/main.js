document.getElementById('lookup-btn').onclick = async () => {
    const target = document.getElementById('target-input').value;
    const resultDiv = document.getElementById('result-display');
    const errorDiv = document.getElementById('error-msg');

    if (!target) return;

    errorDiv.classList.add('hidden');
    
    try {
        const response = await fetch('/lookup', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ target })
        });

        const data = await response.json();

        if (data.success) {
            resultDiv.classList.remove('hidden');
            const info = data.data;

            document.getElementById('res-location').innerText = `${info.city}, ${info.regionName}, ${info.country}`;
            document.getElementById('res-coords').innerText = `${info.lat} / ${info.lon}`;
            document.getElementById('res-isp').innerText = info.isp;
            document.getElementById('res-org').innerText = info.org || "N/A";
            document.getElementById('res-tz').innerText = info.timezone;
            document.getElementById('res-query').innerText = info.query;
        } else {
            errorDiv.innerText = "TRACE_FAILED: " + data.message;
            errorDiv.classList.remove('hidden');
            resultDiv.classList.add('hidden');
        }
    } catch (err) {
        errorDiv.innerText = "NETWORK_ERROR: Unable to reach trace engine.";
        errorDiv.classList.remove('hidden');
    }
};