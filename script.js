const coverUpload = document.getElementById('cover-upload');
const secretUpload = document.getElementById('secret-upload');
const executeBtn = document.getElementById('execute-btn');
const advisorBtn = document.getElementById('advisor-btn');
const reconstructBtn = document.getElementById('reconstruct-btn');
const statusLog = document.getElementById('status-log');

const coverCanvas = document.getElementById('cover-canvas');
const secretCanvas = document.getElementById('secret-canvas');
const stegoCanvas = document.getElementById('stego-canvas');
const stegoPreviewImg = document.getElementById('stego-preview-img');
const stegoPlaceholder = document.getElementById('stego-placeholder');

const senderPlaceholder = document.getElementById('sender-placeholder');
const senderImageContainer = document.getElementById('sender-image-container');
const senderMapPreview = document.getElementById('sender-map-preview');

const receiverPlaceholder = document.getElementById('receiver-placeholder');
const receiverImageContainer = document.getElementById('receiver-image-container');
const receiverMapPreview = document.getElementById('receiver-map-preview');

const stageInputIcon = document.querySelector('#stage-input .stage-icon');
const stageOutputIcon = document.querySelector('#stage-output .stage-icon');

let coverImg = null;
let secretImg = null;
let coverFile = null;
let currentSplit = '5-3';

// Elements for Modal
const modal = document.getElementById('image-modal');
const modalImg = document.getElementById('modal-img');
const modalCaption = document.getElementById('modal-caption');
const closeModal = document.querySelector('.close-modal');
const viewCoverBtn = document.getElementById('view-cover-btn');

// Handle Files
coverUpload.addEventListener('change', (e) => {
    coverFile = e.target.files[0];
    handleImage(e, 'cover');
});
secretUpload.addEventListener('change', (e) => handleImage(e, 'secret'));

function handleImage(e, type) {
    const file = e.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (event) => {
        const img = new Image();
        img.onload = () => {
            if (type === 'cover') {
                coverImg = img;
                viewCoverBtn.disabled = false;
                advisorBtn.disabled = false;
                updateStatus('SYSTEM: Cover Synchronized');
            } else {
                secretImg = img;
                updateStatus('SYSTEM: Tactical Asset Logged');

                senderPlaceholder.classList.add('hidden');
                senderImageContainer.classList.remove('hidden');
                senderMapPreview.src = event.target.result;

                stageInputIcon.innerHTML = `<img src="${event.target.result}" style="width:100%; height:100%; object-fit:cover; border-radius:10px;" class="clickable-bridge-img">`;
                stageInputIcon.querySelector('img').onclick = () => openModal(event.target.result, 'Tactical Intel Source');
            }
            checkEnableBtn();
        };
        img.src = event.target.result;
    };
    reader.readAsDataURL(file);
}

// AI Integration 1: Strategic Advisor
advisorBtn.onclick = async () => {
    if (!coverFile) return;
    updateStatus('AI ADVISOR: Analyzing Texture Entropy...');
    advisorBtn.classList.add('loading');

    const formData = new FormData();
    formData.append('file', coverFile);

    try {
        const response = await fetch('/advisor', { method: 'POST', body: formData });
        const data = await response.json();
        currentSplit = data.split;
        updateStatus(`AI ADVISOR: Split ${data.split} Recommended. ${data.justification}`);
        advisorBtn.innerText = `ADVISOR: ${data.split}`;
    } catch (e) {
        updateStatus('AI ADVISOR: Analysis Failed. Defaulting to 5-3.');
    } finally {
        advisorBtn.classList.remove('loading');
    }
};

// AI Integration 2: Super-Resolution
reconstructBtn.onclick = async () => {
    updateStatus('AI RECONSTRUCT: Enhancing Semantic Map...');
    reconstructBtn.disabled = true;

    const canvas = document.createElement('canvas');
    const img = receiverMapPreview;
    canvas.width = img.naturalWidth;
    canvas.height = img.naturalHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0);

    canvas.toBlob(async (blob) => {
        const formData = new FormData();
        formData.append('file', blob, 'recovered.png');
        formData.append('region', 'South America');

        try {
            const response = await fetch('/reconstruct', { method: 'POST', body: formData });
            const data = await response.json();
            receiverMapPreview.src = data.image;
            updateStatus(`AI RECONSTRUCT: ${data.message}`);
            openModal(data.image, 'AI ENHANCED RECONSTRUCTION');
        } catch (e) {
            updateStatus('AI RECONSTRUCT: Enhancement Failed.');
        } finally {
            reconstructBtn.disabled = false;
        }
    }, 'image/png');
};

// Modal Logic
function openModal(src, caption) {
    modal.style.display = "block";
    modalImg.src = src;
    modalCaption.innerText = caption;
}

closeModal.onclick = () => modal.style.display = "none";
window.onclick = (e) => { if (e.target == modal) modal.style.display = "none"; };

// Clickable previews in phones
senderMapPreview.onclick = () => openModal(senderMapPreview.src, 'Original Tactical Asset');
receiverMapPreview.onclick = () => openModal(receiverMapPreview.src, 'Decoded Operational Map');

// View Cover Button (The Eye)
viewCoverBtn.onclick = () => {
    if (coverImg) openModal(coverImg.src, 'Active Operation Cover');
};

function checkEnableBtn() {
    if (coverImg && secretImg) {
        executeBtn.disabled = false;
        updateStatus('SYSTEM: Ready for Transmission');
    }
}

function updateStatus(msg) {
    statusLog.innerText = msg;
}

// Logic: Dynamic Bit Plane Slicing
executeBtn.addEventListener('click', () => {
    updateStatus(`SYSTEM: Executing ${currentSplit} Fusion...`);

    const width = coverImg.width;
    const height = coverImg.height;

    coverCanvas.width = width;
    coverCanvas.height = height;
    secretCanvas.width = width;
    secretCanvas.height = height;
    stegoCanvas.width = width;
    stegoCanvas.height = height;

    const ctxC = coverCanvas.getContext('2d');
    const ctxS = secretCanvas.getContext('2d');
    const ctxT = stegoCanvas.getContext('2d');

    ctxC.drawImage(coverImg, 0, 0);
    ctxS.drawImage(secretImg, 0, 0, width, height);

    const coverData = ctxC.getImageData(0, 0, width, height);
    const secretData = ctxS.getImageData(0, 0, width, height);
    const stegoData = ctxT.createImageData(width, height);

    let mask_cover, mask_secret, shift;
    if (currentSplit === '6-2') {
        mask_cover = 0xFC; mask_secret = 0xC0; shift = 6;
    } else if (currentSplit === '5-3') {
        mask_cover = 0xF8; mask_secret = 0xE0; shift = 5;
    } else {
        mask_cover = 0xF0; mask_secret = 0xF0; shift = 4;
    }

    for (let i = 0; i < coverData.data.length; i += 4) {
        for (let j = 0; j < 3; j++) {
            const coverByte = coverData.data[i + j];
            const secretByte = secretData.data[i + j];
            stegoData.data[i + j] = (coverByte & mask_cover) | ((secretByte & mask_secret) >> shift);
        }
        stegoData.data[i + 3] = 255;
    }

    ctxT.putImageData(stegoData, 0, 0);

    const stegoURL = stegoCanvas.toDataURL();
    stegoPlaceholder.style.display = 'none';
    stegoPreviewImg.style.display = 'block';
    stegoPreviewImg.src = stegoURL;
    stegoPreviewImg.onclick = () => openModal(stegoURL, `Stego Wire Carrier (${currentSplit} Fused)`);

    updateStatus(`SYSTEM: Secure Payload Fused (${currentSplit})`);

    setTimeout(() => {
        decodeAndShow();
    }, 1200);
});

function decodeAndShow() {
    updateStatus('SYSTEM: Reconstructing at Target...');

    const width = stegoCanvas.width;
    const height = stegoCanvas.height;
    const ctxT = stegoCanvas.getContext('2d');
    const stegoData = ctxT.getImageData(0, 0, width, height);

    const extractedCanvas = document.createElement('canvas');
    extractedCanvas.width = width;
    extractedCanvas.height = height;
    const ctxE = extractedCanvas.getContext('2d');
    const extractedData = ctxE.createImageData(width, height);

    let mask_stego, shift;
    if (currentSplit === '6-2') {
        mask_stego = 0x03; shift = 6;
    } else if (currentSplit === '5-3') {
        mask_stego = 0x07; shift = 5;
    } else {
        mask_stego = 0x0F; shift = 4;
    }

    for (let i = 0; i < stegoData.data.length; i += 4) {
        for (let j = 0; j < 3; j++) {
            extractedData.data[i + j] = (stegoData.data[i + j] & mask_stego) << shift;
        }
        extractedData.data[i + 3] = 255;
    }

    ctxE.putImageData(extractedData, 0, 0);
    const finalResultData = extractedCanvas.toDataURL();

    stageOutputIcon.innerHTML = `<img src="${finalResultData}" style="width:100%; height:100%; object-fit:cover; border-radius:10px;" class="clickable-bridge-img">`;
    stageOutputIcon.querySelector('img').onclick = () => openModal(finalResultData, 'Decoded Intelligence Data');

    receiverPlaceholder.classList.add('hidden');
    receiverImageContainer.classList.remove('hidden');
    receiverMapPreview.src = finalResultData;

    reconstructBtn.classList.remove('hidden');

    updateStatus('SYSTEM: Target Extraction Verified');
}
