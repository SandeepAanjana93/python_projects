// static/script.js

const fileInput = document.getElementById('resumeFile');
const uploadZone = document.getElementById('uploadZone');
const fileStatus = document.getElementById('fileStatus');
const fileName = document.getElementById('fileName');
const clearFileBtn = document.getElementById('clearFileBtn');
const toggleJD = document.getElementById('toggleJD');
const jdContainer = document.getElementById('jdContainer');
const uploadForm = document.getElementById('uploadForm');
const loading = document.getElementById('loading');
const placeholderState = document.getElementById('placeholderState');
const results = document.getElementById('results');

// SVG Ring references
const scoreRing = document.getElementById('scoreRing');
const scoreText = document.getElementById('score');

// Radial gauge configuration
const CIRCUMFERENCE = 2 * Math.PI * 58; // Radius = 58, Circumference = 364.42

// Initialize progress bar
if (scoreRing) {
    scoreRing.style.strokeDasharray = `${CIRCUMFERENCE} ${CIRCUMFERENCE}`;
    scoreRing.style.strokeDashoffset = CIRCUMFERENCE;
}

// -------------------------------------------------------------
// Drag & Drop Setup
// -------------------------------------------------------------
['dragenter', 'dragover'].forEach(eventName => {
    uploadZone.addEventListener(eventName, (e) => {
        e.preventDefault();
        uploadZone.classList.add('dragover');
    }, false);
});

['dragleave', 'drop'].forEach(eventName => {
    uploadZone.addEventListener(eventName, (e) => {
        e.preventDefault();
        uploadZone.classList.remove('dragover');
    }, false);
});

uploadZone.addEventListener('drop', (e) => {
    const dt = e.dataTransfer;
    const files = dt.files;
    
    if (files.length > 0) {
        fileInput.files = files;
        handleFileChange();
    }
}, false);

fileInput.addEventListener('change', handleFileChange);

function handleFileChange() {
    if (fileInput.files.length > 0) {
        const file = fileInput.files[0];
        
        // Validate PDF type
        if (file.type !== 'application/pdf' && !file.name.endsWith('.pdf')) {
            alert('Unsupported file format. Please upload a PDF resume.');
            resetUploadForm();
            return;
        }

        // Display selected file status
        fileName.innerText = `${file.name} (${(file.size / 1024 / 1024).toFixed(2)} MB)`;
        fileStatus.classList.remove('hidden');
    }
}

// Clear / Reset Upload File
clearFileBtn.addEventListener('click', (e) => {
    e.stopPropagation(); // Avoid triggering file selection window
    resetUploadForm();
});

function resetUploadForm() {
    fileInput.value = '';
    fileStatus.classList.add('hidden');
    fileName.innerText = 'Selected Resume';
}

// -------------------------------------------------------------
// Job Description (JD) Toggle Control
// -------------------------------------------------------------
toggleJD.addEventListener('change', () => {
    if (toggleJD.checked) {
        jdContainer.classList.remove('hidden');
        document.getElementById('jobDescription').focus();
    } else {
        jdContainer.classList.add('hidden');
        document.getElementById('jobDescription').value = ""; // clear text
    }
});

// -------------------------------------------------------------
// Smooth ATS Score Radial & Text Counter Animation
// -------------------------------------------------------------
function animateScore(targetScore) {
    let currentScore = 0;
    const duration = 1000; // 1s animation
    const steps = 60;
    const stepDuration = duration / steps;
    const increment = targetScore / steps;

    // Remove existing color classes from ring
    scoreRing.classList.remove('text-rose-500', 'text-amber-500', 'text-brandTeal', 'text-brandIndigo');

    // Add color scheme classes according to score rating
    if (targetScore < 50) {
        scoreRing.classList.add('text-rose-500');
    } else if (targetScore < 75) {
        scoreRing.classList.add('text-amber-500');
    } else {
        scoreRing.classList.add('text-brandTeal');
    }

    const counterInterval = setInterval(() => {
        currentScore += increment;
        if (currentScore >= targetScore) {
            currentScore = targetScore;
            clearInterval(counterInterval);
        }

        const roundedScore = Math.round(currentScore);
        scoreText.innerText = roundedScore;
        
        // Offset percentage calculations
        const offset = CIRCUMFERENCE - (roundedScore / 100) * CIRCUMFERENCE;
        scoreRing.style.strokeDashoffset = offset;
    }, stepDuration);
}

// -------------------------------------------------------------
// Form Submission and Analysis Handlers
// -------------------------------------------------------------
uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (fileInput.files.length === 0) {
        alert("Please upload your resume in PDF format first!");
        return;
    }

    // Toggle States: Display loading scanner screen, hide reports/placeholders
    loading.classList.remove('hidden');
    placeholderState.classList.add('hidden');
    results.classList.add('hidden');

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);
    
    const jdText = document.getElementById('jobDescription').value.trim();
    if (toggleJD.checked && jdText) {
        formData.append("job_description", jdText);
    }

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            body: formData
        });
        
        if (!response.ok) {
            throw new Error('Analysis request failed on backend.');
        }

        const data = await response.json();
        
        // Hide loader and show report dashboard
        loading.classList.add('hidden');
        results.classList.remove('hidden');

        // Update Report type badge
        const hasJD = toggleJD.checked && jdText;
        document.getElementById('scoreType').innerText = hasJD ? "Target Match Check" : "Generic Check";

        // Animate score counter
        animateScore(data.ats_score);

        // Display Matched Skills
        const foundContainer = document.getElementById('foundSkills');
        foundContainer.innerHTML = data.found_skills.length > 0 
            ? data.found_skills.map(s => `
                <span class="bg-brandTeal/10 text-brandTeal border border-brandTeal/20 text-xs font-semibold px-3 py-1.5 rounded-lg capitalize shadow-sm">
                    ${s}
                </span>`).join('')
            : '<span class="text-slate-500 text-xs italic">No matched skills detected.</span>';

        // Display Missing Skills
        const missingContainer = document.getElementById('missingSkills');
        missingContainer.innerHTML = data.missing_skills.length > 0 
            ? data.missing_skills.map(s => `
                <span class="bg-brandFuchsia/10 text-brandFuchsia border border-brandFuchsia/20 text-xs font-semibold px-3 py-1.5 rounded-lg capitalize shadow-sm">
                    ${s}
                </span>`).join('')
            : `<span class="text-slate-500 text-xs italic">${hasJD ? 'None' : 'N/A (Missing skills are not shown in Generic Check)'}</span>`;

        // Display Suggestions
        const suggestionsUl = document.getElementById('suggestions');
        suggestionsUl.innerHTML = data.suggestions.map(sugg => `
            <li class="flex items-start gap-2.5 bg-slate-800/20 border border-slate-700/20 rounded-xl p-3">
                <span class="h-1.5 w-1.5 rounded-full bg-indigo-400 mt-1.5 flex-shrink-0"></span>
                <span>${sugg}</span>
            </li>`).join('');

    } catch (error) {
        console.error("Error:", error);
        alert("An error occurred while compiling your resume report. Please verify backend configurations.");
        
        loading.classList.add('hidden');
        placeholderState.classList.remove('hidden');
    }
});