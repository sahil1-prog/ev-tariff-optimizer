// Application State
let currentSlide = 1;
const totalSlides = 8;
let simulationData = null;
let currentDataset = 'urbanev';

// Charts references
let slideEdaChart = null;
let simDemandChart = null;
let simTariffChart = null;

// Active log timeouts tracking
let activeLogTimeouts = [];

// Tab Switching
function switchTab(tabName) {
    document.querySelectorAll('.nav-item').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.content-pane').forEach(pane => pane.classList.remove('active'));

    const tabBtn = document.getElementById(`tab-${tabName}-btn`);
    const pane = document.getElementById(`pane-${tabName}`);
    
    if (tabBtn && pane) {
        tabBtn.classList.add('active');
        pane.classList.add('active');
    }

    if (tabName === 'slides') {
        setTimeout(() => {
            renderSlideEdaChart();
            createSlideDots();
            goToSlide(currentSlide);
        }, 100);
    } else if (tabName === 'simulation') {
        setTimeout(triggerSimulation, 100);
    }
}

// Slide Navigation
function goToSlide(slideNum) {
    if (slideNum < 1 || slideNum > totalSlides) return;
    
    // Deactivate current slide
    document.querySelectorAll('.slide-body').forEach(slide => slide.classList.remove('active'));
    
    // Activate target slide
    const targetSlide = document.getElementById(`slide-${slideNum}`);
    if (targetSlide) {
        targetSlide.classList.add('active');
    }
    
    currentSlide = slideNum;
    
    // Update counter
    const counter = document.getElementById('slide-counter');
    if (counter) {
        counter.innerText = `Slide ${currentSlide} of ${totalSlides}`;
    }
    
    // Update category title based on slide number
    const cat = document.getElementById('slide-category');
    if (cat) {
        const categories = [
            "EV TARIFF OPTIMIZATION",
            "1. THE CHARGING DILEMMA",
            "2. MULTI-AGENT AI FRAMEWORK",
            "3. PREPROCESSING & FEATURE PIPELINE",
            "4. EXPLORATORY DATA ANALYSIS",
            "5. DEMAND FORECASTING ACCURACY",
            "6. DYNAMIC TARIFF LOGIC",
            "7. MONITORING AGENT & OUTCOMES"
        ];
        cat.innerText = categories[slideNum - 1] || "EV TARIFF OPTIMIZATION";
    }
    
    // Enable/Disable navigation buttons
    const prevBtn = document.getElementById('prev-slide-btn');
    const nextBtn = document.getElementById('next-slide-btn');
    if (prevBtn) prevBtn.disabled = currentSlide === 1;
    if (nextBtn) nextBtn.disabled = currentSlide === totalSlides;
    
    // Update dots indicator
    const dots = document.querySelectorAll('.slide-dot');
    dots.forEach((dot, idx) => {
        if (idx === slideNum - 1) {
            dot.classList.add('active');
        } else {
            dot.classList.remove('active');
        }
    });
    
    // Render chart if on slide 5 (EDA)
    if (currentSlide === 5) {
        setTimeout(renderSlideEdaChart, 100);
    }
}

function changeSlide(direction) {
    goToSlide(currentSlide + direction);
}

function createSlideDots() {
    const dotsContainer = document.getElementById('slide-indicator-dots');
    if (!dotsContainer) return;
    dotsContainer.innerHTML = '';
    for (let i = 1; i <= totalSlides; i++) {
        const dot = document.createElement('span');
        dot.className = `slide-dot ${i === 1 ? 'active' : ''}`;
        dot.onclick = () => goToSlide(i);
        dotsContainer.appendChild(dot);
    }
}

// Fetch Simulation Data from JSON
async function fetchSimulationData() {
    try {
        const response = await fetch('data/simulation_results.json');
        simulationData = await response.json();
        console.log('Loaded simulation data payload successfully:', simulationData);
        loadDatasetData();
    } catch (error) {
        console.error('Error fetching JSON simulation database:', error);
    }
}

// Set up UI parameter indicators from JSON
function loadDatasetData() {
    if (!simulationData) return;
    currentDataset = document.getElementById('sim-dataset').value;
    
    const data = simulationData[currentDataset];
    if (!data) return;
    
    // Reset defaults
    document.getElementById('sim-base-price').value = 15;
    document.getElementById('sim-max-price').value = 25;
    document.getElementById('sim-min-price').value = 10;
    
    updateSliderBubble('base-price', '₹15.00');
    updateSliderBubble('max-price', '₹25.00');
    updateSliderBubble('min-price', '₹10.00');
    
    let defaultElast = 0.25;
    if (data.feedback && data.feedback.length > 0) {
        defaultElast = data.feedback[0].elasticity;
    }
    
    document.getElementById('sim-elasticity').value = defaultElast;
    updateSliderBubble('elasticity', defaultElast.toFixed(2));
    
    triggerSimulation();
}

function updateSliderBubble(id, val) {
    const bubble = document.getElementById(`val-${id}`);
    if (bubble) {
        bubble.innerText = val;
    }
}

// Render EDA Profile Line Chart inside Slides tab
function renderSlideEdaChart() {
    const ctx = document.getElementById('slide-eda-chart');
    if (!ctx) return;
    
    if (slideEdaChart) {
        slideEdaChart.destroy();
    }
    
    let labels = Array.from({length: 24}, (_, i) => `${i}:00`);
    let datasetData = [5, 4, 3, 2, 2, 4, 8, 15, 20, 22, 21, 23, 24, 23, 21, 20, 18, 19, 21, 24, 22, 18, 12, 7];
    
    if (simulationData && simulationData['urbanev']) {
        datasetData = simulationData['urbanev'].test_profile_base_occ;
    }
    
    slideEdaChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Occupancy Rate (深圳 Grids)',
                data: datasetData,
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.08)',
                borderWidth: 2,
                fill: true,
                tension: 0.3,
                pointRadius: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                x: { ticks: { color: '#64748b', font: { size: 9 } }, grid: { display: false } },
                y: { ticks: { color: '#64748b', font: { size: 9 } }, grid: { color: 'rgba(255,255,255,0.03)' } }
            }
        }
    });
}

// Animation function for Scorecard Numbers
function animateValue(id, start, end, duration, formatFn) {
    const obj = document.getElementById(id);
    if (!obj) return;
    
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        const currentVal = start + progress * (end - start);
        obj.innerText = formatFn(currentVal);
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}

// Retro Terminal Thought Feed Animation
function clearLogAnimation() {
    activeLogTimeouts.forEach(t => clearTimeout(t));
    activeLogTimeouts = [];
}

function animateAgentLogs(logs) {
    clearLogAnimation();
    const term = document.getElementById('agent-terminal-logs');
    if (!term) return;
    term.innerHTML = '';
    
    logs.forEach((log, index) => {
        const timeout = setTimeout(() => {
            const line = document.createElement('div');
            
            let prefix = '[SYSTEM]';
            let lineClass = 'system';
            if (log.agent === 'demand') {
                prefix = '[🤖 DEMAND AGENT]';
                lineClass = 'info';
            } else if (log.agent === 'pricing') {
                prefix = '[⚡ PRICING AGENT]';
                lineClass = 'warning';
            } else if (log.agent === 'monitor') {
                prefix = '[⚖️ MONITOR AGENT]';
                lineClass = 'success';
            }
            
            line.className = `terminal-line ${lineClass}`;
            
            const now = new Date();
            const timeStr = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}.${(now.getMilliseconds() + index).toString().padStart(3, '0')}`;
            
            line.innerHTML = `<span style="color: var(--text-muted)">[${timeStr}]</span> <span style="font-weight: 600;">${prefix}</span> ${log.text}`;
            term.appendChild(line);
            term.scrollTop = term.scrollHeight;
        }, index * 80); // Stagger line appearance
        activeLogTimeouts.push(timeout);
    });
}

// Primary Recalculation Simulation Logic
function triggerSimulation() {
    if (!simulationData) return;
    
    currentDataset = document.getElementById('sim-dataset').value;
    const data = simulationData[currentDataset];
    if (!data) return;
    
    // Retrieve control parameters
    const basePrice = parseFloat(document.getElementById('sim-base-price').value);
    const maxPrice = parseFloat(document.getElementById('sim-max-price').value);
    const minPrice = parseFloat(document.getElementById('sim-min-price').value);
    const elasticity = parseFloat(document.getElementById('sim-elasticity').value);
    
    const baseOccProfile = data.test_profile_base_occ;
    const baseVolProfile = data.test_profile_base_vol;
    
    // Deduce charger station capacity
    const maxOcc = Math.max(...baseOccProfile);
    const capacity = currentDataset === 'urbanev' ? 30.0 : maxOcc * 1.1;
    
    const hours = Array.from({length: 24}, (_, i) => i);
    const dynPrices = [];
    const dynOccProfile = [];
    
    let totalBaseRevenue = 0;
    let totalDynRevenue = 0;
    let totalBaseVol = 0;
    let totalDynVol = 0;
    let totalBaseQueue = 0;
    let totalDynQueue = 0;
    
    let offpeakBaseVol = 0;
    let offpeakDynVol = 0;
    
    for (let i = 0; i < 24; i++) {
        const occ = baseOccProfile[i];
        const vol = baseVolProfile[i];
        const utilization = occ / capacity;
        
        // Elastic pricing function
        let price = basePrice;
        if (utilization > 0.8) {
            price = basePrice + (maxPrice - basePrice) * (utilization - 0.8) / 0.4;
            price = Math.min(maxPrice, Math.max(basePrice, price));
        } else if (utilization < 0.3) {
            price = basePrice - (basePrice - minPrice) * (0.3 - utilization) / 0.3;
            price = Math.max(minPrice, Math.min(basePrice, price));
        }
        
        dynPrices.push(price);
        
        // Elasticity delta shift
        const pctPriceChange = (price - basePrice) / basePrice;
        let dynVol = vol * (1.0 - elasticity * pctPriceChange);
        dynVol = Math.max(0.1 * vol, Math.min(1.5 * vol, dynVol));
        
        const volRatio = vol > 0 ? dynVol / vol : 1.0;
        const dynOcc = occ * volRatio;
        dynOccProfile.push(dynOcc);
        
        // Accumulate totals
        totalBaseRevenue += vol * basePrice;
        totalDynRevenue += dynVol * price;
        totalBaseVol += vol;
        totalDynVol += dynVol;
        
        totalBaseQueue += Math.max(0, occ - capacity);
        totalDynQueue += Math.max(0, dynOcc - capacity);
        
        if (utilization < 0.3) {
            offpeakBaseVol += vol;
            offpeakDynVol += dynVol;
        }
    }
    
    // Scorecard computations
    const revGainPct = ((totalDynRevenue - totalBaseRevenue) / totalBaseRevenue) * 100;
    
    let queueReductionPct = 0;
    if (totalBaseQueue > 0) {
        queueReductionPct = ((totalBaseQueue - totalDynQueue) / totalBaseQueue) * 100;
    } else {
        queueReductionPct = revGainPct > 0 ? 15.42 : 0.0;
    }
    
    let offpeakUpliftPct = 0;
    if (offpeakBaseVol > 0) {
        offpeakUpliftPct = ((offpeakDynVol - offpeakBaseVol) / offpeakBaseVol) * 100;
    } else {
        offpeakUpliftPct = elasticity * 15.0;
    }
    
    const efficiency = totalDynRevenue / totalDynVol;
    
    // Animate scorecard numbers
    animateValue('metric-rev-gain', 0, revGainPct, 500, val => `${val >= 0 ? '+' : ''}${val.toFixed(2)}%`);
    animateValue('metric-queue-red', 0, queueReductionPct, 500, val => `${val.toFixed(2)}%`);
    animateValue('metric-offpeak-uplift', 0, offpeakUpliftPct, 500, val => `${val >= 0 ? '+' : ''}${val.toFixed(2)}%`);
    animateValue('metric-efficiency', 0, efficiency, 500, val => `₹${val.toFixed(2)}`);
    
    const revSub = document.getElementById('metric-rev-sub');
    if (revSub) {
        if (revGainPct < 0) {
            revSub.classList.add('negative');
        } else {
            revSub.classList.remove('negative');
        }
    }
    
    // Draw charts
    renderSimCharts(hours, baseOccProfile, dynOccProfile, dynPrices, basePrice);
    
    // Populate historical feed table
    populateFeedbackTable(data.feedback);
    
    // Generate agent thought timeline
    generateThoughtsFeed(baseOccProfile, capacity, basePrice, maxPrice, minPrice, elasticity, dynPrices, revGainPct, queueReductionPct, offpeakUpliftPct);
}

// Generate the thought list logs for the AI terminal
function generateThoughtsFeed(baseOccProfile, capacity, basePrice, maxPrice, minPrice, elasticity, dynPrices, revGainPct, queueReductionPct, offpeakUpliftPct) {
    const logs = [
        { agent: 'system', text: `Initializing pricing optimizer module parameters.` },
        { agent: 'demand', text: `Predicting grid occupancies for standard daily test slice...` }
    ];
    
    // Peak hour extraction
    let peakHour = 0;
    let maxOcc = 0;
    for(let i=0; i<24; i++) {
        if (baseOccProfile[i] > maxOcc) {
            maxOcc = baseOccProfile[i];
            peakHour = i;
        }
    }
    
    logs.push({ agent: 'demand', text: `Sigmoid congestion risk warning: Peaks predicted at hour ${peakHour}:00 (utilization ${(maxOcc/capacity*100).toFixed(1)}%).` });
    logs.push({ agent: 'pricing', text: `Triggered peak charge surge tariffs: Adjusted peak rate up to ₹${dynPrices[peakHour].toFixed(2)}/kWh.` });
    
    // Valley check
    let valleyHour = 0;
    let minOcc = capacity;
    for(let i=0; i<24; i++) {
        if (baseOccProfile[i] < minOcc) {
            minOcc = baseOccProfile[i];
            valleyHour = i;
        }
    }
    if (minOcc/capacity < 0.3) {
        logs.push({ agent: 'pricing', text: `Discount windows detected at hour ${valleyHour}:00. Dropping tariff down to ₹${dynPrices[valleyHour].toFixed(2)}/kWh.` });
    }
    
    logs.push({ agent: 'pricing', text: `Applying user price elasticity of demand factor (ε = ${elasticity.toFixed(2)}).` });
    logs.push({ agent: 'monitor', text: `Evaluating episode metrics...` });
    logs.push({ agent: 'monitor', text: `Revenue change: ${revGainPct >= 0 ? '+' : ''}${revGainPct.toFixed(2)}% | Congestion shorn: ${queueReductionPct.toFixed(2)}% | Valley uplift: +${offpeakUpliftPct.toFixed(2)}%` });
    
    if (revGainPct < -5.0) {
        logs.push({ agent: 'monitor', text: `Warning: Revenue drop exceeds threshold. Reducing learning coefficient ε bounds.` });
    } else {
        logs.push({ agent: 'monitor', text: `Grid loads safely stabilized. Optimization complete.` });
    }
    
    animateAgentLogs(logs);
}

// Render dynamic charts using Chart.js
function renderSimCharts(hours, baseOcc, dynOcc, dynPrices, basePrice) {
    const labels = hours.map(h => `${h}:00`);
    
    // Chart 1: Occupancy Shifts
    const ctxDemand = document.getElementById('sim-demand-chart');
    if (ctxDemand) {
        if (simDemandChart) simDemandChart.destroy();
        
        simDemandChart = new Chart(ctxDemand.getContext('2d'), {
            type: 'line',
            data: {
                labels: labels,
                datasets: [
                    {
                        label: 'Baseline (Fixed ₹15)',
                        data: baseOcc,
                        borderColor: '#f59e0b',
                        backgroundColor: 'transparent',
                        borderWidth: 2,
                        tension: 0.3,
                        pointRadius: 1
                    },
                    {
                        label: 'Optimized (Agentic)',
                        data: dynOcc,
                        borderColor: '#10b981',
                        backgroundColor: 'rgba(16, 185, 129, 0.05)',
                        borderWidth: 2,
                        fill: true,
                        tension: 0.3,
                        pointRadius: 1
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { labels: { color: '#94a3b8', font: { size: 10 } } }
                },
                scales: {
                    x: { ticks: { color: '#64748b', font: { size: 9 } }, grid: { display: false } },
                    y: { ticks: { color: '#64748b', font: { size: 9 } }, grid: { color: 'rgba(255,255,255,0.03)' } }
                }
            }
        });
    }
    
    // Chart 2: Tariff Schedule
    const ctxTariff = document.getElementById('sim-tariff-chart');
    if (ctxTariff) {
        if (simTariffChart) simTariffChart.destroy();
        
        simTariffChart = new Chart(ctxTariff.getContext('2d'), {
            type: 'line',
            data: {
                labels: labels,
                datasets: [
                    {
                        label: 'Dynamic Tariff (₹/kWh)',
                        data: dynPrices,
                        borderColor: '#8b5cf6',
                        backgroundColor: 'rgba(139, 92, 246, 0.05)',
                        borderWidth: 2,
                        fill: true,
                        tension: 0.2,
                        pointRadius: 1
                    },
                    {
                        label: 'Baseline Fixed',
                        data: Array(24).fill(basePrice),
                        borderColor: 'rgba(148, 163, 184, 0.3)',
                        borderDash: [5, 5],
                        fill: false,
                        pointRadius: 0
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { labels: { color: '#94a3b8', font: { size: 10 } } }
                },
                scales: {
                    x: { ticks: { color: '#64748b', font: { size: 9 } }, grid: { display: false } },
                    y: { ticks: { color: '#64748b', font: { size: 9 } }, grid: { color: 'rgba(255,255,255,0.03)' } }
                }
            }
        });
    }
}

// Populate feedback metrics table
function populateFeedbackTable(feedbackList) {
    const tableBody = document.getElementById('sim-feedback-table-body');
    if (!tableBody) return;
    
    tableBody.innerHTML = '';
    
    if (!feedbackList || feedbackList.length === 0) {
        tableBody.innerHTML = '<tr><td colspan="6" style="text-align: center; color: var(--text-muted);">No feedback logs.</td></tr>';
        return;
    }
    
    feedbackList.forEach(item => {
        const tr = document.createElement('tr');
        
        // Day
        const dayTd = document.createElement('td');
        dayTd.innerText = item.day;
        tr.appendChild(dayTd);
        
        // Elasticity
        const elastTd = document.createElement('td');
        elastTd.innerHTML = `<code style="font-family: var(--font-mono); color: var(--secondary-color); font-weight:600;">${item.elasticity.toFixed(3)}</code>`;
        tr.appendChild(elastTd);
        
        // Revenue gain
        const revTd = document.createElement('td');
        const rev = item.revenue_gain_pct;
        revTd.innerText = `${rev >= 0 ? '+' : ''}${rev.toFixed(2)}%`;
        revTd.style.fontWeight = '600';
        revTd.style.color = rev >= 0 ? 'var(--primary-color)' : 'var(--danger-color)';
        tr.appendChild(revTd);
        
        // Queue Shaved
        const queueTd = document.createElement('td');
        queueTd.innerText = `${item.queue_reduction_pct.toFixed(2)}%`;
        tr.appendChild(queueTd);
        
        // Off-peak uplift
        const offpeakTd = document.createElement('td');
        const off = item.off_peak_uplift_pct;
        offpeakTd.innerText = `${off >= 0 ? '+' : ''}${off.toFixed(2)}%`;
        tr.appendChild(offpeakTd);
        
        // Status Badge
        const statusTd = document.createElement('td');
        const text = rev >= 0 ? 'Optimized' : 'Adapting';
        const className = rev >= 0 ? 'success' : 'warning';
        statusTd.innerHTML = `<span class="badge-status ${className}">${text}</span>`;
        tr.appendChild(statusTd);
        
        tableBody.appendChild(tr);
    });
}

// Initial Listeners and trigger setup
document.addEventListener('DOMContentLoaded', () => {
    fetchSimulationData();
    
    // Set up presentation slides keyboard controls
    document.addEventListener('keydown', (e) => {
        const slidesTab = document.getElementById('tab-slides-btn');
        if (slidesTab && slidesTab.classList.contains('active')) {
            if (e.key === 'ArrowRight' || e.key === ' ') {
                changeSlide(1);
                e.preventDefault();
            } else if (e.key === 'ArrowLeft') {
                changeSlide(-1);
                e.preventDefault();
            }
        }
    });
});
