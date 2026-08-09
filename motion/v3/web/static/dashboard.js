async function refreshDashboard()
{
    try
    {
        const response = await fetch("/api/status");

        const status = await response.json();

        buildCards(status);

    }
    catch(err)
    {
        console.log(err);
    }
}

function buildCards(status)
{

    //----------------------------------------
    // Camera
    //----------------------------------------
    const button = document.getElementById("recordButton");
    document.getElementById("recordButton").onclick = toggleRecording;
    
    if(status.Recorder.state == "READY")
    {

        button.innerText = "▶ Start Recording";

    }
    else
    {

        button.innerText = "⏸ Pause Recording";

    }

    document.getElementById("cameraCard").innerHTML = `

        <h2>📹 Camera</h2>

        <div class="status-line">
            <span>Name</span>
            <span>${status.Camera.name}</span>
        </div>

        <div class="status-line">
            <span>Status</span>
            <span class="status-online">
                ${status.Camera.state}
            </span>
        </div>

        <div class="status-line">
            <span>Stream</span>
            <span>${status.Camera.stream}</span>
        </div>

    `;

    //----------------------------------------
    // Detector
    //----------------------------------------

    document.getElementById("detectorCard").innerHTML = `

        <h2>🤖 Detector</h2>

        <div class="status-line">
            <span>Model</span>
            <span>${status.Detector.model}</span>
        </div>

    `;

    //----------------------------------------
    // Recorder
    //----------------------------------------

    document.getElementById("recorderCard").innerHTML = `

        <h2>🔴 Recorder</h2>

        <div class="status-line">
            <span>State</span>
            <span class="status-idle">
                ${status.Recorder.state}
            </span>
        </div>

    `;

    //----------------------------------------
    // Notifications
    //----------------------------------------

    document.getElementById("notificationCard").innerHTML = `

        <h2>📬 Notifications</h2>

        <div class="status-line">
            <span>Status</span>
            <span>${status.NotificationManager.status}</span>
        </div>

    `;

}

refreshDashboard();

setInterval(refreshDashboard,1000);

async function toggleRecording()
{

    await fetch("/api/record/toggle");

}

document
    .getElementById("recordButton")
    .onclick = toggleRecording;