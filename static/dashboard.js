//----------------------------------------------------
// Remote Camera NVR Dashboard
// Part 1/3
//----------------------------------------------------

"use strict";

//----------------------------------------------------
// Configuration
//----------------------------------------------------

const LIVE_URL =
    "http://" +
    TAILSCALE_IP +
    ":8888/camera1/index.m3u8";

//----------------------------------------------------
// Elements
//----------------------------------------------------

const liveVideo =
    document.getElementById("live");

const playbackVideo =
    document.getElementById("playback");

const statusDot =
    document.getElementById("statusDot");

const statusText =
    document.getElementById("statusText");

const videoCodec =
    document.getElementById("videoCodec");

const audioCodec =
    document.getElementById("audioCodec");

const viewers =
    document.getElementById("viewers");

const diskBar =
    document.getElementById("diskBar");

const diskText =
    document.getElementById("diskText");

const recordingsBody =
    document.getElementById("recordingsBody");

//----------------------------------------------------
// HLS
//----------------------------------------------------

let hls = null;

//----------------------------------------------------
// Live Player
//----------------------------------------------------

function playLive() {

    if (hls) {
        hls.destroy();
        hls = null;
    }

    if (Hls.isSupported()) {

        hls = new Hls({

            liveDurationInfinity: true,

            enableWorker: true,

            lowLatencyMode: true

        });

        hls.loadSource(LIVE_URL);

        hls.attachMedia(liveVideo);

    } else {

        liveVideo.src = LIVE_URL;

    }

}

//----------------------------------------------------
// Playback Player
//----------------------------------------------------

function playRecording(file) {

    playbackVideo.pause();

    playbackVideo.src =
        "/recordings/" +
        encodeURIComponent(file);

    playbackVideo.load();

    playbackVideo.play();

}

//----------------------------------------------------
// Camera Status
//----------------------------------------------------

async function refreshStatus() {

    try {

        const r =
            await fetch("/api/status");

        const s =
            await r.json();

        statusText.textContent =
            s.online ? "ONLINE" : "OFFLINE";

        statusDot.className =
            s.online ? "online" : "offline";

        videoCodec.textContent =
            s.video;

        audioCodec.textContent =
            s.audio;

        viewers.textContent =
            s.viewers;

    } catch (e) {

        statusText.textContent = "OFFLINE";

        statusDot.className = "offline";

    }

}

//----------------------------------------------------
// Disk Usage
//----------------------------------------------------

async function refreshDisk() {

    try {

        const r =
            await fetch("/api/disk");

        const d =
            await r.json();

        diskBar.style.width =
            d.percent + "%";

        diskText.textContent =
            d.used +
            " GB used of " +
            d.total +
            " GB (" +
            d.percent +
            "%)";

    } catch (e) {

        diskText.textContent =
            "Unavailable";

    }

}

//----------------------------------------------------
// Recordings
//----------------------------------------------------

async function refreshList() {

    try {

        const r =
            await fetch("/api/recordings");

        const files =
            await r.json();
			
		const selected = new Set();

		document.querySelectorAll(".recordSelect:checked").forEach(cb => {

			selected.add(cb.dataset.file);

		});
		
        recordingsBody.innerHTML = "";

        files.forEach(function(f){

            const row =
                document.createElement("tr");

            row.innerHTML = `

<td>

<input
type="checkbox"
class="recordSelect"
data-file="${f.name}"
${selected.has(f.name) ? "checked" : ""}>


</td>

<td class="filename">

${f.name}

</td>

<td>

${f.date}

</td>

<td>

${f.size} MB

</td>

<td>

<button
class="btn rename"
onclick="renameRecording('${f.name}')">

✏ Rename

</button>

</td>

<td>

<button
class="btn play"
onclick="playRecording('${f.name}')">

▶ Play

</button>

</td>

<td>

<a
class="btn download"
href="/download/${encodeURIComponent(f.name)}">

⬇ Download

</a>

</td>

`;

            recordingsBody.appendChild(row);

        });

        setupSelection();

    }

    catch(e){

        console.log(e);

    }

}

//----------------------------------------------------
// Rename
//----------------------------------------------------

async function renameRecording(file){

    let newName = prompt(

        "New filename:",

        file.replace(".mp4","")

    );

    if(newName===null)
        return;

    newName=newName.trim();

    if(newName==="")
        return;

    const r = await fetch(

        "/rename",

        {

            method:"POST",

            headers:{

                "Content-Type":"application/json"

            },

            body:JSON.stringify({

                old:file,

                new:newName+".mp4"

            })

        }

    );

    const j = await r.json();

    if(j.success){

        refreshList();

    }

    else{

        alert(j.error);

    }

}


//----------------------------------------------------
// Delete
//----------------------------------------------------



//----------------------------------------------------
// Search
//----------------------------------------------------

function filterRecordings(){

    const filter =

        document

        .getElementById("search")

        .value

        .toLowerCase();

    const rows =

        recordingsBody

        .querySelectorAll("tr");

    rows.forEach(function(row){

        row.style.display =

            row.innerText

            .toLowerCase()

            .includes(filter)

            ?

            ""

            :

            "none";

    });

}

//----------------------------------------------------
// Snapshot
//----------------------------------------------------

async function takeSnapshot(){

    try{

        const r = await fetch(

            "/api/snapshot",

            {

                method:"POST"

            }

        );

        const j = await r.json();

        if(!j.success){

            alert(j.error);

            return;

        }

        alert(

            "Snapshot saved:\n"+

            j.file

        );

    }

    catch(e){

        alert("Snapshot failed.");

    }

}


//----------------------------------------------------
// Recording Controls
//----------------------------------------------------



//----------------------------------------------------
// Live Reconnect
//----------------------------------------------------

function reconnectLive(){

    if(

        liveVideo.readyState===0 ||

        liveVideo.error

    ){

        playLive();

    }

}


//----------------------------------------------------
// Dashboard Init
//----------------------------------------------------

function initDashboard(){

    playLive();

    refreshStatus();

    refreshDisk();

    refreshList();

}


//----------------------------------------------------
// Timers
//----------------------------------------------------

setInterval(

    refreshStatus,

    5000

);

setInterval(

    refreshList,

    5000

);

setInterval(

    refreshDisk,

    30000

);

setInterval(

    reconnectLive,

    10000

);


//----------------------------------------------------
// Playback Events
//----------------------------------------------------

playbackVideo.addEventListener(

    "ended",

    function(){

        playbackVideo.pause();

        playbackVideo.currentTime=0;

    }

);

playbackVideo.addEventListener(

    "error",

    function(){

        alert(

            "Unable to play recording."

        );

    }

);

liveVideo.addEventListener(

    "error",

    function(){

        console.log(

            "Live stream error"

        );

    }

);


//----------------------------------------------------
// Start Automatically
//----------------------------------------------------

window.addEventListener(

    "load",

    initDashboard

);


//----------------------------------------------------
// Resume live stream when returning to the tab
//----------------------------------------------------

document.addEventListener("visibilitychange", function () {

    if (!document.hidden) {

        console.log("Dashboard visible again");

        playLive();

    }

});


function fullscreenLive() {

    const video = document.getElementById("live");

    if (!video) return;

    if (video.requestFullscreen) {

        video.requestFullscreen();

    } else if (video.webkitRequestFullscreen) {

        video.webkitRequestFullscreen();

    } else if (video.msRequestFullscreen) {

        video.msRequestFullscreen();

    }

}


//----------------------------------------------------
// Multi-selection
//----------------------------------------------------

function setupSelection(){

    const selectAll =
        document.getElementById("selectAll");

    const deleteBtn =
        document.getElementById("deleteSelectedBtn");

    if(!selectAll || !deleteBtn)
        return;

    const boxes =
        document.querySelectorAll(".recordSelect");

    function updateButton(){

        const checked =
            document.querySelectorAll(".recordSelect:checked");

        deleteBtn.disabled =
            checked.length===0;

    }

    selectAll.checked=false;

    selectAll.onchange=function(){

        boxes.forEach(function(cb){

            cb.checked=
                selectAll.checked;

        });

        updateButton();

    };

    boxes.forEach(function(cb){

        cb.onchange=updateButton;

    });

    updateButton();

}



//----------------------------------------------------
// Delete Selected
//----------------------------------------------------

async function deleteSelected(){

    const checked =
        document.querySelectorAll(".recordSelect:checked");

    if(checked.length===0)
        return;


    const files=[];

    checked.forEach(function(cb){

        files.push(cb.dataset.file);

    });

    const r =
        await fetch(

            "/api/delete_selected",

            {

                method:"POST",

                headers:{

                    "Content-Type":"application/json"

                },

                body:JSON.stringify({

                    files:files

                })

            }

        );

    const j =
        await r.json();

    if(j.deleted>=0){

        refreshList();

    }

    else{

        alert("Delete failed");

    }

}



