/**
 * Plant Disease Detector - Interactive Frontend Controller
 */

document.addEventListener("DOMContentLoaded", () => {
    // DOM Elements
    const dropzone = document.getElementById("dropzone");
    const fileInput = document.getElementById("fileInput");
    const previewContainer = document.getElementById("previewContainer");
    const previewImage = document.getElementById("previewImage");
    const removeImageBtn = document.getElementById("removeImageBtn");
    
    const startCameraBtn = document.getElementById("startCameraBtn");
    const cameraBox = document.getElementById("cameraBox");
    const cameraVideo = document.getElementById("cameraVideo");
    const captureBtn = document.getElementById("captureBtn");
    const closeCameraBtn = document.getElementById("closeCameraBtn");
    
    const analyzeBtn = document.getElementById("analyzeBtn");
    const sampleGrid = document.getElementById("sampleGrid");
    
    const emptyState = document.getElementById("emptyState");
    const loadingState = document.getElementById("loadingState");
    const resultContent = document.getElementById("resultContent");
    
    const resultBanner = document.getElementById("resultBanner");
    const bannerIcon = document.getElementById("bannerIcon");
    const bannerStatus = document.getElementById("bannerStatus");
    const diagnosisTitle = document.getElementById("diagnosisTitle");
    const pathogenText = document.getElementById("pathogenText");
    
    const metricCrop = document.getElementById("metricCrop");
    const metricConfidence = document.getElementById("metricConfidence");
    const metricSeverity = document.getElementById("metricSeverity");
    const metricTime = document.getElementById("metricTime");
    
    const topCandidatesContainer = document.getElementById("topCandidatesContainer");
    
    const tabButtons = document.querySelectorAll(".tab-btn");
    const tabContents = document.querySelectorAll(".tab-content");
    
    const overviewText = document.getElementById("overviewText");
    const symptomsList = document.getElementById("symptomsList");
    const organicList = document.getElementById("organicList");
    const chemicalList = document.getElementById("chemicalList");
    const preventionList = document.getElementById("preventionList");
    
    const printReportBtn = document.getElementById("printReportBtn");
    
    // Encyclopedia Modal
    const openLibraryBtn = document.getElementById("openLibraryBtn");
    const libraryModal = document.getElementById("libraryModal");
    const closeLibraryBtn = document.getElementById("closeLibraryBtn");
    const librarySearch = document.getElementById("librarySearch");
    const cropFiltersContainer = document.getElementById("cropFiltersContainer");
    const libraryGrid = document.getElementById("libraryGrid");

    let currentFile = null;
    let currentBase64 = null;
    let cameraStream = null;
    let allDiseases = [];
    let activeCropFilter = "All";

    // -------------------------------------------------------------
    // Initial Load & Samples Setup
    // -------------------------------------------------------------
    loadSamples();
    loadDiseaseLibrary();

    async function loadSamples() {
        try {
            const res = await fetch("/api/samples");
            const data = await res.json();
            if (data.samples && sampleGrid) {
                sampleGrid.innerHTML = data.samples.map(s => `
                    <div class="sample-item" data-filename="${s.filename}" title="${s.title}">
                        <img class="sample-thumb" src="${s.url}" alt="${s.title}" loading="lazy">
                        <div class="sample-info">
                            <div class="sample-name">${s.title}</div>
                        </div>
                    </div>
                `).join("");

                document.querySelectorAll(".sample-item").forEach(item => {
                    item.addEventListener("click", () => {
                        const filename = item.dataset.filename;
                        testSample(filename, item.querySelector("img").src);
                    });
                });
            }
        } catch (e) {
            console.error("Failed to load sample gallery:", e);
        }
    }

    function testSample(filename, src) {
        showPreview(src);
        currentFile = null;
        currentBase64 = null;
        triggerSamplePrediction(filename);
    }

    async function triggerSamplePrediction(filename) {
        showLoading();
        try {
            const res = await fetch("/api/predict-json", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ sample_name: filename })
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || "Prediction failed");
            renderResult(data);
        } catch (err) {
            alert("Analysis failed: " + err.message);
            resetView();
        }
    }

    // -------------------------------------------------------------
    // Drag & Drop / File Input
    // -------------------------------------------------------------
    dropzone.addEventListener("click", () => fileInput.click());

    fileInput.addEventListener("change", (e) => {
        if (e.target.files && e.target.files[0]) {
            handleSelectedFile(e.target.files[0]);
        }
    });

    ["dragenter", "dragover"].forEach(name => {
        dropzone.addEventListener(name, (e) => {
            e.preventDefault();
            dropzone.classList.add("dragover");
        });
    });

    ["dragleave", "drop"].forEach(name => {
        dropzone.addEventListener(name, (e) => {
            e.preventDefault();
            dropzone.classList.remove("dragover");
        });
    });

    dropzone.addEventListener("drop", (e) => {
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            handleSelectedFile(e.dataTransfer.files[0]);
        }
    });

    function handleSelectedFile(file) {
        if (!file.type.startsWith("image/")) {
            alert("Please select a valid image file (JPEG, PNG, WEBP).");
            return;
        }
        currentFile = file;
        currentBase64 = null;
        
        const reader = new FileReader();
        reader.onload = (e) => {
            showPreview(e.target.result);
            analyzeBtn.disabled = false;
        };
        reader.readAsDataURL(file);
    }

    function showPreview(url) {
        previewImage.src = url;
        previewContainer.style.display = "block";
        dropzone.style.display = "none";
        analyzeBtn.disabled = false;
    }

    removeImageBtn.addEventListener("click", () => {
        resetImage();
        resetView();
    });

    function resetImage() {
        currentFile = null;
        currentBase64 = null;
        fileInput.value = "";
        previewImage.src = "";
        previewContainer.style.display = "none";
        dropzone.style.display = "block";
        analyzeBtn.disabled = true;
    }

    // -------------------------------------------------------------
    // Camera Support (HTML5 getUserMedia)
    // -------------------------------------------------------------
    startCameraBtn.addEventListener("click", async () => {
        try {
            cameraStream = await navigator.mediaDevices.getUserMedia({
                video: { facingMode: "environment", width: { ideal: 1280 } },
                audio: false
            });
            cameraVideo.srcObject = cameraStream;
            cameraVideo.play();
            cameraBox.style.display = "block";
            dropzone.style.display = "none";
            previewContainer.style.display = "none";
        } catch (err) {
            alert("Unable to access camera: " + err.message + "\nPlease grant camera permission or use file upload.");
        }
    });

    captureBtn.addEventListener("click", () => {
        if (!cameraVideo.videoWidth) return;
        const canvas = document.createElement("canvas");
        canvas.width = cameraVideo.videoWidth;
        canvas.height = cameraVideo.videoHeight;
        const ctx = canvas.getContext("2d");
        ctx.drawImage(cameraVideo, 0, 0, canvas.width, canvas.height);
        const dataUrl = canvas.toDataURL("image/jpeg", 0.95);

        stopCamera();
        currentBase64 = dataUrl;
        currentFile = null;
        showPreview(dataUrl);
        analyzeImage();
    });

    closeCameraBtn.addEventListener("click", () => {
        stopCamera();
        dropzone.style.display = "block";
    });

    function stopCamera() {
        if (cameraStream) {
            cameraStream.getTracks().forEach(track => track.stop());
            cameraStream = null;
        }
        cameraBox.style.display = "none";
    }

    // -------------------------------------------------------------
    // Analyze Action
    // -------------------------------------------------------------
    analyzeBtn.addEventListener("click", analyzeImage);

    async function analyzeImage() {
        if (!currentFile && !currentBase64) return;
        showLoading();

        try {
            let res;
            if (currentFile) {
                const formData = new FormData();
                formData.append("file", currentFile);
                res = await fetch("/api/predict", {
                    method: "POST",
                    body: formData
                });
            } else if (currentBase64) {
                res = await fetch("/api/predict-json", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ image_base64: currentBase64 })
                });
            }

            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || "Analysis request failed");
            renderResult(data);
        } catch (err) {
            alert("Diagnosis error: " + err.message);
            resetView();
        }
    }

    function showLoading() {
        emptyState.style.display = "none";
        resultContent.style.display = "none";
        loadingState.style.display = "block";
    }

    function resetView() {
        emptyState.style.display = "block";
        loadingState.style.display = "none";
        resultContent.style.display = "none";
    }

    // -------------------------------------------------------------
    // Render Results & Metrics
    // -------------------------------------------------------------
    function renderResult(data) {
        loadingState.style.display = "none";
        emptyState.style.display = "none";
        resultContent.style.display = "block";

        const p = data.prediction;
        const isHealthy = p.is_healthy;

        // Banner styling
        resultBanner.className = `result-banner ${isHealthy ? 'healthy' : 'diseased'}`;
        bannerIcon.textContent = isHealthy ? "🛡️" : "⚠️";
        bannerStatus.textContent = isHealthy ? "Plant Is Healthy" : "Disease Detected";
        diagnosisTitle.textContent = `${p.crop}: ${p.condition}`;
        pathogenText.textContent = p.pathogen && p.pathogen !== "N/A" ? `Pathogen: ${p.pathogen}` : "";

        // Metrics
        metricCrop.textContent = p.crop;
        metricConfidence.textContent = `${p.confidence_percent}%`;
        metricSeverity.textContent = p.severity;
        metricSeverity.style.color = isHealthy ? "var(--success)" : (p.severity === "Critical" ? "var(--danger)" : "var(--warning)");
        metricTime.textContent = `${data.inference_time_ms} ms`;

        // Probability Chart
        topCandidatesContainer.innerHTML = data.top_candidates.map(c => `
            <div class="candidate-bar">
                <div class="candidate-header">
                    <span>${c.crop} - ${c.condition}</span>
                    <span>${c.confidence_percent}%</span>
                </div>
                <div class="bar-track">
                    <div class="bar-fill" style="width: ${c.confidence_percent}%; background: ${c.is_healthy ? '#10b981' : (c.confidence_percent > 40 ? '#ef4444' : '#0284c7')}"></div>
                </div>
            </div>
        `).join("");

        // Tab Content: Overview & Symptoms
        overviewText.textContent = p.description;
        symptomsList.innerHTML = (p.symptoms || []).map(s => `<li>${s}</li>`).join("");

        // Tab Content: Organic Remedies
        organicList.innerHTML = (p.organic_remedies || []).map(r => `<li>${r}</li>`).join("");

        // Tab Content: Chemical Treatments
        chemicalList.innerHTML = (p.chemical_treatments || []).map(c => `<li>${c}</li>`).join("");

        // Tab Content: Prevention
        preventionList.innerHTML = (p.prevention || []).map(pr => `<li>${pr}</li>`).join("");

        // Scroll result into view on mobile
        if (window.innerWidth < 960) {
            resultContent.scrollIntoView({ behavior: "smooth" });
        }
    }

    // -------------------------------------------------------------
    // Tabs Navigation
    // -------------------------------------------------------------
    tabButtons.forEach(btn => {
        btn.addEventListener("click", () => {
            tabButtons.forEach(b => b.classList.remove("active"));
            tabContents.forEach(c => c.classList.remove("active"));

            btn.classList.add("active");
            const target = btn.dataset.tab;
            document.getElementById(target).classList.add("active");
        });
    });

    // -------------------------------------------------------------
    // Print / PDF Export
    // -------------------------------------------------------------
    printReportBtn.addEventListener("click", () => {
        window.print();
    });

    // -------------------------------------------------------------
    // Encyclopedia / Disease Library Modal
    // -------------------------------------------------------------
    openLibraryBtn.addEventListener("click", () => {
        libraryModal.classList.add("open");
    });

    closeLibraryBtn.addEventListener("click", () => {
        libraryModal.classList.remove("open");
    });

    libraryModal.addEventListener("click", (e) => {
        if (e.target === libraryModal) libraryModal.classList.remove("open");
    });

    async function loadDiseaseLibrary() {
        try {
            const [disRes, cropsRes] = await Promise.all([
                fetch("/api/diseases"),
                fetch("/api/crops")
            ]);
            const disData = await disRes.json();
            const cropsData = await cropsRes.json();

            allDiseases = disData.diseases || [];

            // Render crop filter chips
            const crops = ["All", ...(cropsData.crops || [])];
            cropFiltersContainer.innerHTML = crops.map(c => `
                <button class="filter-chip ${c === 'All' ? 'active' : ''}" data-crop="${c}">${c}</button>
            `).join("");

            document.querySelectorAll(".filter-chip").forEach(chip => {
                chip.addEventListener("click", () => {
                    document.querySelectorAll(".filter-chip").forEach(ch => ch.classList.remove("active"));
                    chip.classList.add("active");
                    activeCropFilter = chip.dataset.crop;
                    filterLibrary();
                });
            });

            filterLibrary();
        } catch (err) {
            console.error("Failed to load disease encyclopedia:", err);
        }
    }

    librarySearch.addEventListener("input", filterLibrary);

    function filterLibrary() {
        const query = librarySearch.value.toLowerCase().trim();
        const filtered = allDiseases.filter(d => {
            const matchCrop = (activeCropFilter === "All") || (d.crop.toLowerCase() === activeCropFilter.toLowerCase());
            const matchQuery = !query || 
                d.condition.toLowerCase().includes(query) || 
                d.crop.toLowerCase().includes(query) || 
                d.description.toLowerCase().includes(query);
            return matchCrop && matchQuery;
        });

        libraryGrid.innerHTML = filtered.map(d => `
            <div class="library-card">
                <span class="library-card-crop">${d.crop}</span>
                <h5 class="library-card-title">${d.condition}</h5>
                <span class="library-card-status ${d.is_healthy ? 'healthy' : 'diseased'}">
                    ${d.is_healthy ? '🌿 Healthy State' : `⚠️ ${d.severity} Severity`}
                </span>
                <p style="font-size: 0.78rem; color: var(--slate-600); margin-top: 0.35rem; line-height: 1.4;">
                    ${d.description.substring(0, 110)}...
                </p>
            </div>
        `).join("");
    }
});
