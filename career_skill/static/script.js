document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements selection
    const careerForm = document.getElementById('career-form');
    const formSection = document.getElementById('form-section');
    const loadingSection = document.getElementById('loading-section');
    const resultSection = document.getElementById('result-section');
    const backBtn = document.getElementById('back-btn');
    const themeToggle = document.getElementById('theme-toggle');
    const userNameDisplay = document.getElementById('user-display-name');
    const recsContainer = document.getElementById('recommendations-container');
    
    const downloadJsonBtn = document.getElementById('download-json-btn');
    const downloadPdfBtn = document.getElementById('download-pdf-btn');

    let globalResponseData = null; // Export backup ke liye storage

    // ================= 1. THEME TOGGLE ENGINE (DARK MODE) =================
    themeToggle.addEventListener('click', () => {
        const currentTheme = document.documentElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        document.documentElement.setAttribute('data-theme', newTheme);
        // Icon change handle karna
        const icon = themeToggle.querySelector('i');
        if (newTheme === 'dark') {
            icon.className = 'fa-solid fa-sun';
        } else {
            icon.className = 'fa-solid fa-moon';
        }
    });

    // ================= 2. FORM SUBMISSION & API CALL =================
    careerForm.addEventListener('submit', async (e) => {
        e.preventDefault(); // Default page refresh rokna

        // Fetching input values
        const name = document.getElementById('name').value.trim();
        const education = document.getElementById('education').value.trim();
        const skills = document.getElementById('skills').value.trim();
        const interests = document.getElementById('interests').value.trim();
        const experience = document.getElementById('experience').value;
        const industry = document.getElementById('industry').value.trim();

        // Frontend Client Side Validation
        if (!name || !education || !skills || !interests || !experience) {
            alert('Bhai, please saare mandatory fields sahi se fill karo!');
            return;
        }

        // UI View state switch: Form chhupao, Loader dikhao
        formSection.classList.add('hidden');
        loadingSection.classList.remove('hidden');

        // Payload data structured mapping
        const payload = { name, education, skills, interests, experience, industry };

        try {
            // POST call to Flask predict API route endpoint
            const response = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            const data = await response.json();

            if (!response.ok || data.error) {
                throw new Error(data.error || 'Server processing error.');
            }

            // Data short backup global pointer context me save karna
            globalResponseData = data;

            // Success callback: Populate report screen dashboard
            renderResults(data);

        } catch (err) {
            alert(`Error: ${err.message}`);
            // Fallback: Kuch galat hone par wapas screen reverse switch karna
            loadingSection.classList.add('hidden');
            formSection.classList.remove('hidden');
        }
    });

    // ================= 3. RENDER RESULTS VIEW MODULE =================
    function renderResults(data) {
        userNameDisplay.textContent = data.name;
        recsContainer.innerHTML = ''; // Pehle ka data clear karna

        // Top 3 Recommendations dynamic creation loop
        data.recommendations.forEach((rec, index) => {
            const card = document.createElement('div');
            card.className = 'career-card animated-fade-in';
            // Smooth micro delay cascades visual effects ke liye
            card.style.animationDelay = `${index * 0.15}s`;

            // Skills array mapping logic to individual small badges markup tags
            const tagsMarkup = rec.required_skills.map(s => `<span class="tag">${s}</span>`).join('');

            card.innerHTML = `
                <div class="card-top">
                    <div class="card-title">
                        <span class="rank-badge">#${index + 1}</span>
                        <h3>${rec.career}</h3>
                    </div>
                    <span class="match-badge">${rec.confidence}% Match</span>
                </div>
                
                <div class="progress-container">
                    <div class="progress-bar" id="pbar-${index}"></div>
                </div>

                <div class="details-grid">
                    <div class="detail-item">
                        <span class="detail-label">Role Overview</span>
                        <span class="detail-content">${rec.description}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Core Competencies</span>
                        <div class="tags">${tagsMarkup}</div>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Recommended Roadmap</span>
                        <span class="detail-content">${rec.roadmap}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Expected Compensation</span>
                        <span class="salary-tag"><i class="fa-solid fa-money-bill-wave"></i> ${rec.salary}</span>
                    </div>
                </div>
            `;

            recsContainer.appendChild(card);

            // Microtimeout trigger animation smoothness framework load hone k bad bar bars grow krwane k lie
            setTimeout(() => {
                const bar = document.getElementById(`pbar-${index}`);
                if (bar) bar.style.width = `${rec.confidence}%`;
            }, 100);
        });

        // View Layout state switch: Loader band karo, Results sheet show karo
        loadingSection.classList.add('hidden');
        resultSection.classList.remove('hidden');
    }

    // ================= 4. BACK OPERATIONS NAVIGATION =================
    backBtn.addEventListener('click', () => {
        resultSection.classList.add('hidden');
        formSection.classList.remove('hidden');
    });

    // ================= 5. RAW DATA JSON EXPORT EXECUTOR =================
    downloadJsonBtn.addEventListener('click', () => {
        if (!globalResponseData) return;
        
        const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(globalResponseData, null, 4));
        const downloadAnchor = document.createElement('a');
        downloadAnchor.setAttribute("href", dataStr);
        downloadAnchor.setAttribute("download", `CareerAI_Report_${globalResponseData.name}.json`);
        document.body.appendChild(downloadAnchor);
        downloadAnchor.click();
        downloadAnchor.remove();
    });

    // ================= 6. DYNAMIC PDF GENERATOR USING HTML2PDF =================
    downloadPdfBtn.addEventListener('click', () => {
        const element = document.getElementById('pdf-export-content');
        
        // Custom configurations setup layout mapping options
        const options = {
            margin:       15,
            filename:     `CareerAI_Recommendation_Report.pdf`,
            image:        { type: 'jpeg', quality: 0.98 },
            html2canvas:  { scale: 2, useCORS: true },
            jsPDF:        { unit: 'mm', format: 'a4', orientation: 'portrait' }
        };

        // Execution structure block engine handler
        html2pdf().set(options).from(element).save();
    });
});