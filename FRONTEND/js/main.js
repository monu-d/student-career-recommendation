/**
 * Main JavaScript for PENGYPATH Dashboard
 * Handles dashboard functionality and API integration
 */

// API Service is loaded from api.js

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeDashboard();
    checkAuthentication();
});

// Expose a simple auth flag for inline scripts in HTML pages
const isLoggedIn = !!localStorage.getItem('jwt_token');

/**
 * Initialize dashboard functionality
 */
function initializeDashboard() {
    // Setup navigation
    setupNavigation();
    
    // Load user information
    loadUserInfo();
    
    // Initialize section-specific functionality
    initializeSkillsSection();
    initializeProjectsSection();
}

/**
 * Check if user is authenticated
 */
function checkAuthentication() {
    const token = localStorage.getItem('jwt_token');
    if (!token && !window.location.pathname.includes('index.html')) {
        window.location.href = 'index.html';
    }
}

/**
 * Setup navigation between sections
 */
function setupNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    
    navItems.forEach(item => {
        item.addEventListener('click', function() {
            // Remove active class from all items
            navItems.forEach(nav => nav.classList.remove('active'));
            
            // Add active class to clicked item
            this.classList.add('active');
            
            // Show corresponding section
            const sectionName = this.getAttribute('onclick').match(/'([^']+)'/)[1];
            showSection(sectionName);
        });
    });
}

/**
 * Show specific section
 */
async function showSection(sectionName) {
    // Validate that student profile and skills are filled before accessing certain sections
    if (['assessment', 'recommendation', 'roadmap'].includes(sectionName)) {
        const profileFilled = await isStudentProfileFilled();
        const skillsFilled = await areSkillsFilled();
        
        if (!profileFilled || !skillsFilled) {
            showSectionAccessWarning(profileFilled, skillsFilled);
            return;
        }
    }
    
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });
    
    // Show target section
    const targetSection = document.getElementById(sectionName);
    if (targetSection) {
        targetSection.classList.add('active');
    }
    
    // Load section-specific data
    loadSectionData(sectionName);
    if (sectionName === 'assessment') {
        setTimeout(() => loadCareerPathAnalyzerContent(), 100);
    }
}

/**
 * Check if student profile is filled
 */
async function isStudentProfileFilled() {
    try {
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/student/profile', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        const data = await response.json();
        
        if (data.success && data.data) {
            const profile = data.data;
            // Check if essential fields are filled
            return profile.full_name && profile.email && profile.education_level && profile.field_of_study;
        }
        return false;
    } catch (error) {
        console.error('Error checking student profile:', error);
        return false;
    }
}

/**
 * Check if skills are filled
 */
async function areSkillsFilled() {
    try {
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/skills/all', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        const data = await response.json();
        
        if (data.success && data.data) {
            const technicalSkills = data.data.technical_skills || [];
            const softSkills = data.data.soft_skills || [];
            // Check if at least one skill is added
            return technicalSkills.length > 0 || softSkills.length > 0;
        }
        return false;
    } catch (error) {
        console.error('Error checking skills:', error);
        alert('Failed to check skills. Please try again later.'); // User-friendly error message
        return false;
    }
}

/**
 * Show section access warning
 */
function showSectionAccessWarning(profileFilled, skillsFilled) {
    let message = 'Please complete the following before accessing this section:\n\n';
    
    if (!profileFilled) {
        message += '• Fill in your Student Information\n';
    }
    
    if (!skillsFilled) {
        message += '• Add your Skills (at least one technical or soft skill)\n';
    }
    
    showNotification(message, 'warning');
    
    // Redirect to student-info section
    setTimeout(() => {
        document.querySelectorAll('.content-section').forEach(section => {
            section.classList.remove('active');
        });
        
        const studentInfoSection = document.getElementById('student-info');
        if (studentInfoSection) {
            studentInfoSection.classList.add('active');
        }
        
        // Update navigation
        document.querySelectorAll('.nav-item').forEach(item => {
            item.classList.remove('active');
        });
        const studentInfoNavItem = document.querySelector('.nav-item[data-section="student-info"]') || document.querySelector('.nav-item[onclick*="student-info"]');
        if (studentInfoNavItem) {
            studentInfoNavItem.classList.add('active');
        }
    }, 100);
}

/**
 * Load Career Path Analyzer content
 */
function loadCareerPathAnalyzerContent() {
    const contentDiv = document.getElementById('careerPathContent');
    if (!contentDiv) return;
    
    contentDiv.innerHTML = `
        <div class="coding-test-block" style="margin-top: 20px; padding: 20px 60px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border: 1px solid #333; border-radius: 12px; text-align: center; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4); position: relative; overflow: hidden;">
            <div style="position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: radial-gradient(circle, rgba(79, 142, 247, 0.1) 0%, transparent 70%); animation: pulse 4s ease-in-out infinite;"></div>
            <div style="position: relative; z-index: 1;">
                <div style="margin-bottom: 10px; background: linear-gradient(135deg, #4f8ef7 0%, #6c5ce7 100%); width: 45px; height: 45px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(79, 142, 247, 0.4);">
                    <i class="fas fa-code" style="font-size: 20px; color: #fff;"></i>
                </div>
                <h3 style="color: #fff; margin-bottom: 5px; font-size: 18px; font-weight: 700; letter-spacing: -0.5px;">Coding Assessment</h3>
                <p style="color: #a0a0a0; margin-bottom: 15px; font-size: 12px; line-height: 1.4;">Test your programming skills with AI-generated coding problems</p>
                <button class="btn-primary" onclick="startCodingTest()" style="padding: 8px 40px; background: linear-gradient(135deg, #4f8ef7 0%, #6c5ce7 100%); color: white; border: none; border-radius: 8px; cursor: pointer; font-size: 13px; font-weight: 600; letter-spacing: 0.5px; box-shadow: 0 4px 20px rgba(79, 142, 247, 0.4); transition: all 0.3s ease;">Start Coding Assessment</button>
            </div>
            <style>
                @keyframes pulse {
                    0%, 100% { opacity: 0.5; transform: scale(1); }
                    50% { opacity: 0.8; transform: scale(1.1); }
                }
                .btn-primary:hover {
                    transform: translateY(-2px);
                    box-shadow: 0 6px 28px rgba(79, 142, 247, 0.5);
                }
            </style>
        </div>
    `;
}

/**
 * Start assessment
 */
function startAssessment(assessmentTitle) {
    showNotification(`${assessmentTitle} starting...`, 'info');
}

/**
 * Start coding test
 */
async function startCodingTest() {
    try {
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/coding/current-question', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        const data = await response.json();
        
        if (data.success && data.data) {
            showCodingQuestion(data.data);
        } else {
            showNotification(data.message || 'Failed to load question', 'error');
        }
    } catch (error) {
        console.error('Error loading coding question:', error);
        showNotification('Failed to load question', 'error');
    }
}

/**
 * Show coding question interface
 */
function showCodingQuestion(questionData) {
    const contentDiv = document.getElementById('careerPathContent');
    if (!contentDiv) return;
    
    contentDiv.innerHTML = `
        <div class="coding-question-container">
            <div class="question-header">
                <h2><i class="fas fa-code"></i> Coding Question</h2>
                <span class="question-meta">
                    <span class="difficulty-badge ${questionData.difficulty || 'medium'}">${questionData.difficulty || 'Medium'}</span>
                </span>
            </div>
            <div class="question-text">
                <h3>Problem:</h3>
                <p>${questionData.question_text}</p>
            </div>
            <div class="code-editor-section">
                <div class="editor-header">
                    <h3>Your Solution</h3>
                    <select id="languageSelect" class="language-select">
                        <option value="python">Python</option>
                        <option value="javascript">JavaScript</option>
                        <option value="java">Java</option>
                        <option value="cpp">C++</option>
                        <option value="c">C</option>
                    </select>
                </div>
                <textarea id="codeEditor" class="code-editor" placeholder="Write your code here..."></textarea>
            </div>
            <div class="action-buttons">
                <button class="btn-secondary" onclick="cancelCodingAssessment()">Cancel</button>
                <button class="btn-primary" onclick="submitCode('${questionData.question_text}')">Submit Solution</button>
            </div>
        </div>
    `;
}

/**
 * Submit code for analysis
 */
async function submitCode(questionText) {
    try {
        const code = document.getElementById('codeEditor').value;
        const language = document.getElementById('languageSelect').value;
        
        if (!code.trim()) {
            showNotification('Please write your code before submitting', 'warning');
            return;
        }
        
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/coding/submit', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                code: code,
                language: language,
                question_text: questionText
            })
        });
        
        const data = await response.json();
        
        if (data.success && data.data) {
            showCodeAnalysisResult(data.data);
            showNotification('Code submitted successfully!', 'success');
        } else {
            showNotification(data.message || 'Failed to submit code', 'error');
        }
    } catch (error) {
        console.error('Error submitting code:', error);
        showNotification('Failed to submit code', 'error');
    }
}

/**
 * Show code analysis results
 */
function showCodeAnalysisResult(analysis) {
    const contentDiv = document.getElementById('careerPathContent');
    if (!contentDiv) return;
    
    const feedback = analysis.feedback;
    const isEstimated = analysis.is_estimated || false;
    
    contentDiv.innerHTML = `
        <div class="analysis-result-container">
            <div class="result-header">
                <h2><i class="fas fa-chart-bar"></i> Code Analysis Results</h2>
                <div class="score-badge">
                    Score: ${analysis.score}/100
                    ${isEstimated ? '<span class="estimated-badge" style="background: #f39c12; color: white; padding: 2px 8px; border-radius: 12px; font-size: 11px; margin-left: 8px;">ESTIMATED</span>' : ''}
                </div>
            </div>
            
            <div class="score-breakdown">
                <div class="score-item">
                    <span class="score-label">Correctness</span>
                    <div class="score-bar">
                        <div class="score-fill" style="width: ${feedback.correctness}%"></div>
                    </div>
                    <span class="score-value">${feedback.correctness}%</span>
                </div>
                <div class="score-item">
                    <span class="score-label">Efficiency</span>
                    <div class="score-bar">
                        <div class="score-fill" style="width: ${feedback.efficiency}%"></div>
                    </div>
                    <span class="score-value">${feedback.efficiency}%</span>
                </div>
                <div class="score-item">
                    <span class="score-label">Style</span>
                    <div class="score-bar">
                        <div class="score-fill" style="width: ${feedback.style}%"></div>
                    </div>
                    <span class="score-value">${feedback.style}%</span>
                </div>
            </div>
            
            ${feedback.errors.length > 0 ? `
            <div class="feedback-section errors">
                <h3><i class="fas fa-exclamation-triangle"></i> Errors</h3>
                <ul>
                    ${feedback.errors.map(error => `<li>${error}</li>`).join('')}
                </ul>
            </div>
            ` : ''}
            
            ${feedback.warnings.length > 0 ? `
            <div class="feedback-section warnings">
                <h3><i class="fas fa-exclamation-circle"></i> Warnings</h3>
                <ul>
                    ${feedback.warnings.map(warning => `<li>${warning}</li>`).join('')}
                </ul>
            </div>
            ` : ''}
            
            ${feedback.suggestions.length > 0 ? `
            <div class="feedback-section suggestions">
                <h3><i class="fas fa-lightbulb"></i> Suggestions for Improvement</h3>
                <ul>
                    ${feedback.suggestions.map(suggestion => `<li>${suggestion}</li>`).join('')}
                </ul>
            </div>
            ` : ''}
            
            <div class="action-buttons">
                <button class="btn-secondary" onclick="cancelCodingAssessment()">Try Again</button>
                <button class="btn-primary" onclick="showCareerRecommendationsFromAssessment()">
                    <i class="fas fa-briefcase"></i> Show Career Recommendations
                </button>
            </div>
        </div>
    `;
}

/**
 * Show career recommendations based on coding assessment score and skills
 */
async function showCareerRecommendationsFromAssessment() {
    try {
        showNotification('Generating career recommendations based on your skills and coding score...', 'info');
        
        const token = localStorage.getItem('jwt_token');
        if (!token) {
            showNotification('Please login to get career recommendations', 'error');
            return;
        }
        
        const response = await fetch('/api/recommendations/ai-generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            }
        });
        
        const data = await response.json();
        
        if (data.success && data.data) {
            window.careerRecommendations = data.data;
            displayRecommendations(window.careerRecommendations);
            // Remove the "Show Career Recommendations" button after displaying results
            const btn = document.getElementById('showCareerRecommendationsBtn');
            if (btn) {
                btn.remove();
            }
        } else {
            showNotification(data.message || 'Failed to generate recommendations', 'error');
        }
    } catch (error) {
        console.error('Error fetching career recommendations:', error);
        showNotification('Failed to fetch career recommendations', 'error');
    }
}

/**
 * Display career recommendations from API
 */
function displayCareerRecommendations(recommendations) {
    const contentDiv = document.getElementById('careerPathContent');
    if (!contentDiv) return;
    
    if (!recommendations || recommendations.length === 0) {
        contentDiv.innerHTML = `
            <div class="analysis-result-container">
                <div class="result-header">
                    <h2><i class="fas fa-briefcase"></i> Career Recommendations</h2>
                </div>
                <div class="feedback-section">
                    <p>No career recommendations available at this time. Please complete your skills profile first.</p>
                </div>
                <div class="action-buttons">
                    <button class="btn-secondary" onclick="cancelCodingAssessment()">Back</button>
                </div>
            </div>
        `;
        return;
    }
    
    const recommendationsHtml = recommendations.map((rec, index) => `
        <div class="recommendation-card clickable-card" style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 1px solid #0f3460;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            cursor: pointer;
            transition: all 0.3s ease;
        " onclick="showCareerRoadmap('${rec.career_name || rec.career_path?.career_name || 'Career Option'}')"
            onmouseover="this.style.transform='translateY(-5px)'; this.style.boxShadow='0 8px 25px rgba(0,0,0,0.4)'"
            onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='0 4px 15px rgba(0,0,0,0.3)'">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                <h3 style="color: #e94560; margin: 0; font-size: 1.3em;">
                    ${index + 1}. ${rec.career_name || rec.career_path?.career_name || 'Career Option'}
                </h3>
                <div style="
                    background: #e94560;
                    color: white;
                    padding: 5px 15px;
                    border-radius: 20px;
                    font-weight: bold;
                    font-size: 0.9em;
                ">
                    ${rec.match_score || rec.match_percentage || 0}% Match
                </div>
            </div>
            
            ${rec.reason ? `<p style="color: #eaeaea; margin-bottom: 15px; line-height: 1.6;">${rec.reason}</p>` : ''}
            
            ${rec.salary_range ? `
                <div style="margin-bottom: 10px;">
                    <span style="color: #00d9ff; font-weight: bold;">💰 Salary Range:</span>
                    <span style="color: #eaeaea;">${rec.salary_range}</span>
                </div>
            ` : ''}
            
            ${rec.growth_potential ? `
                <div style="margin-bottom: 10px;">
                    <span style="color: #00d9ff; font-weight: bold;">📈 Growth Potential:</span>
                    <span style="color: #eaeaea;">${rec.growth_potential}</span>
                </div>
            ` : ''}
            
            ${rec.required_skills_to_improve && rec.required_skills_to_improve.length > 0 ? `
                <div style="margin-top: 15px;">
                    <span style="color: #ffd700; font-weight: bold;">🎯 Skills to Improve:</span>
                    <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px;">
                        ${rec.required_skills_to_improve.map(skill => `
                            <span style="
                                background: rgba(233, 69, 96, 0.2);
                                color: #e94560;
                                padding: 4px 12px;
                                border-radius: 15px;
                                font-size: 0.85em;
                                border: 1px solid rgba(233, 69, 96, 0.3);
                            ">${skill}</span>
                        `).join('')}
                    </div>
                </div>
            ` : ''}
        </div>
    `).join('');
    
    contentDiv.innerHTML = `
        <div class="analysis-result-container">
            <div class="result-header">
                <h2><i class="fas fa-briefcase"></i> Your Personalized Career Recommendations</h2>
                <p style="color: #888; margin-top: 10px;">Based on your coding assessment score and skills profile</p>
            </div>
            
            ${recommendationsHtml}
            
            <div class="action-buttons" style="margin-top: 30px;">
                <button class="btn-secondary" onclick="cancelCodingAssessment()">Back to Assessment</button>
                <button class="btn-primary" onclick="showCareerRecommendationsFromAssessment()">
                    <i class="fas fa-sync"></i> Refresh Recommendations
                </button>
            </div>
        </div>
    `;
}

/**
 * Cancel coding assessment
 */
function cancelCodingAssessment() {
    loadCareerPathAnalyzerContent();
}

/**
 * Generate AI career recommendations from code analysis score
 */
async function generateCareerRecommendationsFromScore(score) {
    try {
        const contentDiv = document.getElementById('careerPathContent');
        if (contentDiv) {
            contentDiv.innerHTML += `
                <div id="recommendation-loading" style="text-align: center; padding: 30px;">
                    <i class="fas fa-spinner fa-spin" style="font-size: 2em; color: #4f8ef7;"></i>
                    <p style="margin-top: 15px; color: #ccc;">Generating AI career recommendations based on your score...</p>
                </div>
            `;
        }

        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/recommendations/ai-generate', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            }
        });

        const data = await response.json();

        // Remove loading indicator
        const loadingEl = document.getElementById('recommendation-loading');
        if (loadingEl) loadingEl.remove();

        if (data.success && data.data) {
            displayAIRecommendationsFromScore(data.data, score);
            showNotification('AI career recommendations generated successfully!', 'success');
        } else {
            showNotification(data.message || 'Failed to generate recommendations', 'error');
        }
    } catch (error) {
        console.error('Error generating recommendations:', error);
        const loadingEl = document.getElementById('recommendation-loading');
        if (loadingEl) loadingEl.remove();
        showNotification('Failed to generate AI recommendations', 'error');
    }
}

/**
 * Display AI career recommendations inline after score
 */
function displayAIRecommendationsFromScore(recommendations, score) {
    const contentDiv = document.getElementById('careerPathContent');
    if (!contentDiv) return;

    // Check if recommendations section already exists
    let recSection = document.getElementById('inline-recommendations');
    if (recSection) {
        recSection.remove();
    }

    const recommendationsHTML = `
        <div id="inline-recommendations" style="margin-top: 30px; animation: fadeIn 0.5s ease;">
            <div class="result-header" style="margin-bottom: 20px;">
                <h2><i class="fas fa-robot" style="color: #4f8ef7;"></i> AI Career Recommendations</h2>
                <p style="color: #9fb3c8; font-size: 14px;">Based on your coding score: <strong style="color: #4f8ef7;">${score}/100</strong></p>
            </div>
            <div class="recommendations-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px;">
                ${recommendations.map((rec, idx) => `
                    <div class="stat-card" style="cursor: pointer; transition: transform 0.3s, box-shadow 0.3s;" 
                         onclick="selectCareerForRoadmap('${rec.career_name}')"
                         onmouseover="this.style.transform='translateY(-5px)'; this.style.boxShadow='0 8px 24px rgba(79, 142, 247, 0.3)';"
                         onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none';">
                        <div class="stat-icon" style="background: linear-gradient(135deg, #4f8ef7, #667eea);">${idx + 1}</div>
                        <div class="stat-info">
                            <h3>${rec.career_name}</h3>
                            <p class="stat-value" style="color: #4f8ef7;">${rec.match_score}% Match</p>
                            <span class="stat-label">AI-Powered Career Match</span>
                            <p style="margin-top: 10px; color: #ccc; font-size: 13px; line-height: 1.5;">${rec.reason}</p>
                            <p style="margin-top: 8px; color: #9fb3c8; font-size: 12px;">
                                <i class="fas fa-money-bill-wave"></i> <strong>Salary:</strong> ${rec.salary_range || 'N/A'}
                            </p>
                            <p style="margin-top: 6px; color: #9fb3c8; font-size: 12px;">
                                <i class="fas fa-chart-line"></i> <strong>Growth:</strong> ${rec.growth_potential || 'N/A'}
                            </p>
                            <p style="margin-top: 6px; color: #f39c12; font-size: 12px;">
                                <i class="fas fa-graduation-cap"></i> <strong>Skills to improve:</strong> ${(rec.required_skills_to_improve || []).join(', ') || 'None'}
                            </p>
                            <p style="margin-top: 10px; color: #4f8ef7; font-size: 11px; font-style: italic;">
                                <i class="fas fa-hand-pointer"></i> Click to view detailed roadmap
                            </p>
                        </div>
                    </div>
                `).join('')}
            </div>
            <div style="text-align: center; margin-top: 25px;">
                <button class="btn-primary" onclick="showSection('recommendation')">
                    <i class="fas fa-compass"></i> Go to Recommendations Page
                </button>
            </div>
        </div>
    `;

    contentDiv.insertAdjacentHTML('beforeend', recommendationsHTML);
}

/**
 * Select career for roadmap (from inline recommendations)
 */
function selectCareerForRoadmap(careerName) {
    // Store the selected career in session storage for the roadmap page
    sessionStorage.setItem('selectedCareerForRoadmap', careerName);
    showNotification(`Selected: ${careerName} - Opening detailed roadmap...`, 'success');

    // Navigate to recommendation section with a slight delay
    setTimeout(() => {
        showSection('recommendation');
    }, 500);
}

/**
 * Load section-specific data
 */
async function loadSectionData(sectionName) {
    try {
        switch(sectionName) {
            case 'student-info':
                await loadStudentProfile();
                break;
            case 'skills':
                await loadSkills();
                break;
            case 'assessment':
                await loadCareerPathAnalyzer();
                break;
            case 'recommendation':
                await loadRecommendations();
                break;
            case 'roadmap':
                await loadRoadmap();
                break;
        }
    } catch (error) {
        console.error('Error loading section data:', error);
        showNotification('Failed to load data', 'error');
    }
}

/**
 * Load user information
 */
function loadUserInfo() {
    const user = JSON.parse(localStorage.getItem('user') || 'null');
    if (user) {
        // Update user display
        const userNameElement = document.querySelector('.user-name');
        if (userNameElement) {
            userNameElement.textContent = user.firstname || user.username || 'User';
        }
    }
}

/**
 * Load student profile
 */
async function loadStudentProfile() {
    try {
        const response = await api.getStudentProfile();
        if (response.success && response.data) {
            populateStudentForm(response.data);
        }
    } catch (error) {
        console.error('Error loading student profile:', error);
    }
}

/**
 * Populate student form with data
 */
function populateStudentForm(profile) {
    const fields = {
        'studentNameInput': profile.full_name,
        'studentEmailInput': profile.email,
        'studentPhoneInput': profile.phone,
        'studentDOBInput': profile.date_of_birth,
        'educationLevel': profile.education_level,
        'fieldOfStudyInput': profile.field_of_study,
        'passedOutInput': profile.graduation_year,
        'educationGapInput': profile.education_gap,
        'bioInput': profile.bio,
        'linkedInInput': profile.linkedin_profile,
        'portfolioInput': profile.portfolio_website
    };
    
    Object.keys(fields).forEach(fieldId => {
        const element = document.getElementById(fieldId);
        if (element && fields[fieldId]) {
            element.value = fields[fieldId];
        }
    });

}

/**
 * Save student information
 */
// Helper to safely read input values
function getInputValue(id, fallback = '') {
    const el = document.getElementById(id);
    return el ? el.value : fallback;
}

function getNumberValue(id, fallback = null) {
    const val = getInputValue(id, '');
    if (val === '') return fallback;
    const parsed = parseInt(val, 10);
    return Number.isNaN(parsed) ? fallback : parsed;
}

async function saveStudentInfo() {
    try {
        // Check if user is logged in
        const token = localStorage.getItem('jwt_token');
        if (!token) {
            showNotification('Please login to save student information', 'error');
            return;
        }
        
        // Get form data
        const formData = {
            full_name: getInputValue('studentNameInput'),
            email: getInputValue('studentEmailInput'),
            phone: getInputValue('studentPhoneInput'),
            date_of_birth: getInputValue('studentDOBInput'),
            education_level: getInputValue('educationLevel'),
            field_of_study: getInputValue('fieldOfStudyInput'),
            graduation_year: getNumberValue('passedOutInput'),
            education_gap: getNumberValue('educationGapInput', 0) || 0,
            bio: getInputValue('bioInput'),
            linkedin_profile: getInputValue('linkedInInput'),
            portfolio_website: getInputValue('portfolioInput')
        };
        
        // Validate required fields
        if (!formData.full_name || formData.full_name.trim() === '') {
            showNotification('Please enter your full name', 'error');
            return;
        }
        
        if (!formData.email || formData.email.trim() === '') {
            showNotification('Please enter your email address', 'error');
            return;
        }
        
        console.log('Saving student information:', formData);
        
        const response = await api.updateStudentProfile(formData);
        
        console.log('Save response:', response);
        
        if (response.success) {
            showNotification('Student information saved successfully', 'success');
            // Redirect to skills section
            setTimeout(() => {
                // Hide all dashboard sections
                document.querySelectorAll('.content-section').forEach(section => {
                    section.classList.remove('active');
                });
                
                // Show skills section
                const skillsSection = document.getElementById('skills');
                if (skillsSection) {
                    skillsSection.classList.add('active');
                } else {
                    // Standalone pages can navigate directly
                    window.location.href = 'dashboard-skills.html';
                    return;
                }
                
                // Update navigation
                document.querySelectorAll('.nav-item').forEach(item => {
                    item.classList.remove('active');
                });
                const skillsNavItem = document.querySelector('.nav-item[data-section="skills"]') || document.querySelector('.nav-item[onclick*="skills"]');
                if (skillsNavItem) {
                    skillsNavItem.classList.add('active');
                }
            }, 500);
        } else {
            showNotification(response.message || 'Failed to save information', 'error');
        }
    } catch (error) {
        console.error('Error saving student info:', error);
        if (error.message && error.message.includes('401')) {
            showNotification('Session expired. Please login again.', 'error');
        } else if (error.message && error.message.includes('403')) {
            showNotification('You do not have permission to save information', 'error');
        } else {
            showNotification('Failed to save information. Please try again.', 'error');
        }
    }
}

/**
 * Initialize skills section
 */
function initializeSkillsSection() {
    // Add skill buttons
    const addTechSkillBtn = document.querySelector('.btn-add[onclick*="addTechnicalSkill"]');
    if (addTechSkillBtn) {
        addTechSkillBtn.addEventListener('click', addTechnicalSkill);
    }
}

/**
 * Load skills
 */
async function loadSkills() {
    try {
        const response = await api.getAllSkills();
        if (response.success && response.data) {
            displayTechnicalSkills(response.data.technical_skills);
            displaySoftSkills(response.data.soft_skills);
        }
    } catch (error) {
        console.error('Error loading skills:', error);
    }
}

/**
 * Display technical skills
 */
function displayTechnicalSkills(skills) {
    const container = document.getElementById('technicalSkillsList');
    if (!container) return;
    
    container.innerHTML = skills.map(skill => `
        <span>
            <input type="checkbox" id="tech-${skill.skill_name}" ${skill.proficiency_level > 0 ? 'checked' : ''}>
            <label for="tech-${skill.skill_name}">${skill.skill_name} (${skill.proficiency_level}%)</label>
        </span>
    `).join('');
}

/**
 * Display soft skills
 */
function displaySoftSkills(skills) {
    const container = document.getElementById('softSkillsList');
    if (!container) return;
    
    container.innerHTML = skills.map(skill => `
        <span>
            <input type="checkbox" id="soft-${skill.skill_name}" ${skill.proficiency_level > 0 ? 'checked' : ''}>
            <label for="soft-${skill.skill_name}">${skill.skill_name} (${skill.proficiency_level}%)</label>
        </span>
    `).join('');
}

/**
 * Add technical skill
 */
async function addTechnicalSkill() {
    const skillName = prompt('Enter technical skill name:');
    if (!skillName) return;
    
    const proficiency = prompt('Enter proficiency level (0-100):', '50');
    
    try {
        const response = await api.addTechnicalSkill({
            skill_name: skillName,
            skill_category: 'other',
            proficiency_level: parseInt(proficiency) || 50
        });
        
        if (response.success) {
            showNotification('Technical skill added successfully', 'success');
            await loadSkills();
        } else {
            showNotification(response.message || 'Failed to add skill', 'error');
        }
    } catch (error) {
        console.error('Error adding technical skill:', error);
        showNotification('Failed to add skill', 'error');
    }
}

/**
 * Initialize projects section
 */
function initializeProjectsSection() {
    // Project modal handling is already in the HTML
}

/**
 * Initialize career path analyzer section
 */
async function loadCareerPathAnalyzer() {
    try {
        // Check if user already has career path analysis
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/career-path/history', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        const data = await response.json();
        
        if (data.success && data.data && data.data.length > 0) {
            // Display existing analysis
            const latestAnalysis = data.data[0];
            displayCareerPaths(JSON.parse(latestAnalysis.career_paths), true);
        }
    } catch (error) {
        console.error('Error loading career path analysis:', error);
    }
}

/**
 * Analyze career path using AI
 */
async function analyzeCareerPath() {
    try {
        const loadingDiv = document.getElementById('careerPathLoading');
        const resultsDiv = document.getElementById('careerPathResults');
        const container = document.getElementById('careerPathsContainer');
        
        // Show loading
        loadingDiv.style.display = 'block';
        resultsDiv.style.display = 'none';
        
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/career-path/analyze', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        // Hide loading
        loadingDiv.style.display = 'none';
        
        if (data.success && data.data) {
            displayCareerPaths(data.data.career_paths, data.data.is_cached);
            showNotification('Career path analysis completed successfully', 'success');
            
            // Store recommendations for later use
            window.careerRecommendations = data.data.career_paths.map(path => ({
                career_name: path.career_name,
                match_score: path.match_score,
                reason: path.reason,
                required_skills_to_improve: path.required_skills_to_improve
            }));
        } else {
            showNotification(data.message || 'Failed to analyze career path', 'error');
        }
    } catch (error) {
        console.error('Error analyzing career path:', error);
        showNotification('Failed to analyze career path', 'error');
        
        // Hide loading on error
        document.getElementById('careerPathLoading').style.display = 'none';
    }
}

/**
 * Display career paths
 */
function displayCareerPaths(careerPaths, isCached = false) {
    const resultsDiv = document.getElementById('careerPathResults');
    const container = document.getElementById('careerPathsContainer');
    
    if (!careersPaths || careerPaths.length === 0) {
        container.innerHTML = '<p>No career paths available</p>';
        resultsDiv.style.display = 'block';
        return;
    }
    
    container.innerHTML = careerPaths.map((path, index) => `
        <div class="stat-card" style="margin-bottom: 20px; cursor: pointer;" onclick="selectCareerPath('${path.career_name}')">
            <div class="stat-icon">${index + 1}</div>
            <div class="stat-info">
                <h3>${path.career_name}</h3>
                <p class="stat-value">${path.match_score}% Match</p>
                <span class="stat-label">Career Match Score</span>
                <p style="margin-top: 10px; color: #ccc;">${path.reason}</p>
                <p style="margin-top: 8px; color: #9fb3c8;">
                    <strong>Salary Range:</strong> ${path.salary_range || 'N/A'}
                </p>
                <p style="margin-top: 8px; color: #9fb3c8;">
                    <strong>Growth Potential:</strong> ${path.growth_potential || 'N/A'}
                </p>
                <p style="margin-top: 8px; color: #f39c12;">
                    <strong>Skills to Improve:</strong> ${(path.required_skills_to_improve || []).join(', ') || 'None'}
                </p>
            </div>
        </div>
    `).join('');
    
    if (isCached) {
        container.innerHTML += `
            <p style="margin-top: 20px; color: #9fb3c8; font-style: italic;">
                * Results from previous analysis. Click "Re-analyze" to update with your latest skills.
            </p>
            <button class="btn-primary" onclick="reanalyzeCareerPath()" style="margin-top: 10px;">Re-analyze Career Path</button>
        `;
    }
    
    resultsDiv.style.display = 'block';
}

/**
 * Select career path
 */
function selectCareerPath(careerName) {
    selectedCareerName = careerName;
    showNotification(`Selected: ${careerName}`, 'success');
}

/**
 * Re-analyze career path
 */
async function reanalyzeCareerPath() {
    try {
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/career-path/reanalyze', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success && data.data) {
            displayCareerPaths(data.data.career_paths, false);
            showNotification('Career path re-analyzed successfully', 'success');
            
            // Update stored recommendations
            window.careerRecommendations = data.data.career_paths.map(path => ({
                career_name: path.career_name,
                match_score: path.match_score,
                reason: path.reason,
                required_skills_to_improve: path.required_skills_to_improve
            }));
        } else {
            showNotification(data.message || 'Failed to re-analyze', 'error');
        }
    } catch (error) {
        console.error('Error re-analyzing career path:', error);
        showNotification('Failed to re-analyze career path', 'error');
    }
}

/**
 * Display assessment types
 */
function displayAssessmentTypes(types) {
    // Assessment types are already displayed in the HTML
    // This function can be used to dynamically update if needed
}

/**
 * Start assessment
 */
let activeAssessmentSessionId = null;
let activeAssessmentQuestions = null;
let currentAssessmentSectionIndex = 0;
const assessmentSectionOrder = ['aptitude', 'reasoning', 'verbal', 'technical', 'coding'];

async function startTest() {
    try {
        const startResponse = await api.startAssessment(1);
        if (startResponse.success && startResponse.data) {
            activeAssessmentSessionId = startResponse.data.session_id;
            activeAssessmentQuestions = startResponse.data.questions || {};
            currentAssessmentSectionIndex = 0;
            renderAssessmentSectionFlow();
            showNotification('Assessment started successfully', 'success');
        } else {
            showNotification(startResponse.message || 'Failed to start assessment', 'error');
        }
    } catch (error) {
        console.error('Error starting assessment:', error);
        showNotification(error.message || 'Failed to start assessment', 'error');
    }
}

function renderAssessmentSectionFlow() {
    const assessmentRoot = document.getElementById('assessment');
    if (!assessmentRoot || !activeAssessmentQuestions) return;
    const section = assessmentSectionOrder[currentAssessmentSectionIndex];
    const items = activeAssessmentQuestions[section] || [];
    const isLast = currentAssessmentSectionIndex === assessmentSectionOrder.length - 1;

    const sectionHtml = items.map((item, idx) => {
        if (section === 'coding') {
            return `
                <div class="stat-card" style="margin-bottom:16px;">
                    <h3>${idx + 1}. ${item.problem || ''}</h3>
                    <p><strong>Difficulty:</strong> ${item.difficulty || 'medium'}</p>
                    <p><strong>Sample Input:</strong> ${item.sample_input || ''}</p>
                    <p><strong>Sample Output:</strong> ${item.sample_output || ''}</p>
                    <textarea id="answer_${section}_${idx}" class="info-input" style="width:100%;min-height:90px;" placeholder="Type your answer"></textarea>
                </div>
            `;
        }
        return `
            <div class="stat-card" style="margin-bottom:16px;">
                <h3>${idx + 1}. ${item.question || ''}</h3>
                ${(item.options || []).map(opt => `
                    <label style="display:block; margin:6px 0;">
                        <input type="radio" name="answer_${section}_${idx}" value="${(opt || '').charAt(0)}"> ${opt}
                    </label>
                `).join('')}
            </div>
        `;
    }).join('');

    assessmentRoot.innerHTML = `
        <div class="section-header">
            <h1><i class="fas fa-clipboard-check"></i> ${section.charAt(0).toUpperCase() + section.slice(1)} Assessment</h1>
            <p>Section ${currentAssessmentSectionIndex + 1} of ${assessmentSectionOrder.length}</p>
        </div>
        <div>${sectionHtml}</div>
        <div style="text-align:center; margin-top:20px;">
            <button class="btn-primary" onclick="${isLast ? 'submitAssessmentFlow()' : 'nextAssessmentSection()'}">
                ${isLast ? 'Submit Assessment' : 'Next'}
            </button>
        </div>
    `;
}

function nextAssessmentSection() {
    currentAssessmentSectionIndex += 1;
    renderAssessmentSectionFlow();
}

async function submitAssessmentFlow() {
    try {
        const answers = {};
        assessmentSectionOrder.forEach(section => {
            const items = activeAssessmentQuestions[section] || [];
            answers[section] = items.map((_, idx) => {
                if (section === 'coding') {
                    const el = document.getElementById(`answer_${section}_${idx}`);
                    return { user_answer: el ? el.value : '' };
                }
                const selected = document.querySelector(`input[name="answer_${section}_${idx}"]:checked`);
                return { user_answer: selected ? selected.value : '' };
            });
        });

        const submitResponse = await api.submitAssessment(activeAssessmentSessionId, answers, 100);
        if (submitResponse.success && submitResponse.data) {
            showNotification('Assessment submitted successfully', 'success');
            window.careerRecommendations = submitResponse.data.career_recommendations || [];
            // Don't display recommendations automatically, let user click the button
            showSection('recommendation');
        } else {
            showNotification(submitResponse.message || 'Failed to submit assessment', 'error');
        }
    } catch (error) {
        console.error('Submit assessment flow failed:', error);
        showNotification('Failed to submit assessment', 'error');
    }
}

/**
 * Load recommendations
 */
async function loadRecommendations() {
    try {
        // Don't automatically load recommendations, show a button instead
        const container = document.getElementById('career-cards-container') || document.querySelector('#recommendation .stats-grid');
        if (container) {
            container.innerHTML = `
                <div class="stat-card" style="text-align: center; padding: 40px;">
                    <div class="stat-icon"> careers</div>
                    <div class="stat-info">
                        <h3>Ready to discover your career path?</h3>
                        <p style="margin-top: 15px; color: #ccc;">Click the button below to generate personalized career recommendations based on your skills and assessment.</p>
                    </div>
                </div>
            `;
        }

        // Add or update the "Show Career Recommendations" button
        const existingBtn = document.getElementById('showCareerRecommendationsBtn');
        if (!existingBtn) {
            const buttonContainer = document.querySelector('#recommendation');
            if (buttonContainer) {
                buttonContainer.insertAdjacentHTML('beforeend', `
                    <div style="text-align: center; margin-top: 30px;">
                        <button id="showCareerRecommendationsBtn" class="btn-primary" onclick="showCareerRecommendationsFromAssessment()">
                            <i class="fas fa-compass"></i> Show Career Recommendations
                        </button>
                    </div>
                `);
            }
        }
    } catch (error) {
        console.error('Error loading recommendations section:', error);
    }
}

/**
 * Generate AI career recommendations based on coding assessment and skills
 */
async function generateAIRecommendations() {
    try {
        const token = localStorage.getItem('jwt_token');
        const btn = document.getElementById('generateAiRecommendationsBtn');
        
        // Show loading state
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating Recommendations...';
        btn.disabled = true;
        
        const response = await fetch('/api/recommendations/ai-generate', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        // Reset button
        btn.innerHTML = '<i class="fas fa-robot"></i> Generate AI Career Recommendations';
        btn.disabled = false;
        
        if (data.success && data.data) {
            displayAIRecommendations(data.data);
            showNotification('AI career recommendations generated successfully', 'success');
        } else {
            showNotification(data.message || 'Failed to generate recommendations', 'error');
        }
    } catch (error) {
        console.error('Error generating AI recommendations:', error);
        showNotification('Failed to generate AI recommendations', 'error');
        
        // Reset button on error
        const btn = document.getElementById('generateAiRecommendationsBtn');
        if (btn) {
            btn.innerHTML = '<i class="fas fa-robot"></i> Generate AI Career Recommendations';
            btn.disabled = false;
        }
    }
}

/**
 * Display AI career recommendations
 */
function displayAIRecommendations(recommendations) {
    const container = document.getElementById('career-cards-container');
    if (!container) return;
    
    window.careerRecommendations = recommendations;
    
    if (!recommendations || recommendations.length === 0) {
        container.innerHTML = '<div class="stat-card"><div class="stat-info"><h3>No recommendations available</h3><p>Please complete the coding assessment and add your skills first.</p></div></div>';
        return;
    }
    
    container.innerHTML = recommendations.map((rec, idx) => `
        <div class="stat-card" style="margin-bottom: 20px; cursor: pointer; transition: transform 0.2s, box-shadow 0.2s;" onclick="selectCareerForRoadmap('${rec.career_name}')" onmouseover="this.style.transform='translateY(-5px)'; this.style.boxShadow='0 8px 24px rgba(79, 142, 247, 0.3)';" onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none';">
            <div class="stat-icon">${idx + 1}</div>
            <div class="stat-info">
                <h3>${rec.career_name}</h3>
                <p class="stat-value">${rec.match_score}% Match</p>
                <span class="stat-label">AI-Powered Career Match</span>
                <p style="margin-top: 10px; color: #ccc; font-size: 14px;">${rec.reason}</p>
                <p style="margin-top: 8px; color: #9fb3c8; font-size: 13px;">
                    <strong>Salary Range:</strong> ${rec.salary_range || 'N/A'}
                </p>
                <p style="margin-top: 8px; color: #9fb3c8; font-size: 13px;">
                    <strong>Growth Potential:</strong> ${rec.growth_potential || 'N/A'}
                </p>
                <p style="margin-top: 8px; color: #f39c12; font-size: 13px;">
                    <strong>Skills to Improve:</strong> ${(rec.required_skills_to_improve || []).join(', ') || 'None'}
                </p>
                <p style="margin-top: 10px; color: #4f8ef7; font-size: 12px; font-style: italic;">
                    <i class="fas fa-mouse-pointer"></i> Click to view detailed roadmap
                </p>
            </div>
        </div>
    `).join('');
    
    // Show roadmap selection hint
    document.getElementById('roadmap-selection').style.display = 'block';
}

/**
 * Select career for roadmap view
 */
let selectedCareerForRoadmapName = '';

function selectCareerForRoadmap(careerName) {
    selectedCareerForRoadmapName = careerName;
    showNotification(`Selected: ${careerName}. Generating roadmap...`, 'info');
    
    // Navigate to roadmap section
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });
    
    const roadmapSection = document.getElementById('roadmap');
    if (roadmapSection) {
        roadmapSection.classList.add('active');
    }
    
    // Update navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    const roadmapNavItem = document.querySelector('.nav-item[data-section="roadmap"]') || document.querySelector('.nav-item[onclick*="roadmap"]');
    if (roadmapNavItem) {
        roadmapNavItem.classList.add('active');
    }
    
    // Generate and display roadmap for selected career
    generateCareerRoadmap(careerName);
}

/**
 * Generate career roadmap for selected career
 */
async function generateCareerRoadmap(careerName) {
    try {
        const token = localStorage.getItem('jwt_token');
        const response = await fetch('/api/roadmap/generate', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                selected_career: careerName
            })
        });
        
        const data = await response.json();
        
        if (data.success && data.data) {
            displayDetailedRoadmap(data.data.roadmap, careerName);
            showNotification(`Roadmap generated for ${careerName}`, 'success');
        } else {
            showNotification(data.message || 'Failed to generate roadmap', 'error');
        }
    } catch (error) {
        console.error('Error generating roadmap:', error);
        showNotification('Failed to generate roadmap', 'error');
    }
}

/**
 * Display detailed roadmap
 */
function displayDetailedRoadmap(roadmap, careerName) {
    const container = document.querySelector('.roadmap-container');
    if (!container) return;
    
    if (!roadmap || !roadmap.phases || roadmap.phases.length === 0) {
        container.innerHTML = '<div class="roadmap-item"><div class="roadmap-content"><h3>No roadmap available</h3><p>Please try generating the roadmap again.</p></div></div>';
        return;
    }
    
    // Show back button
    document.getElementById('backToRecommendationsBtn').style.display = 'inline-block';
    
    container.innerHTML = `
        <div style="margin-bottom: 30px; text-align: center;">
            <h2 style="color: #fff; margin-bottom: 10px;">Roadmap for ${roadmap.career || careerName}</h2>
            <p style="color: #9fb3c8;">Follow this comprehensive path to achieve your career goals</p>
        </div>
    ` + roadmap.phases.map((phase, idx) => `
        <div class="roadmap-item ${idx === 0 ? 'current' : ''}">
            <div class="roadmap-marker">
                ${idx === 0 ? '🔄' : '🔒'}
            </div>
            <div class="roadmap-content">
                <h3>Phase ${phase.phase_number}: ${phase.phase_name}</h3>
                <p style="color: #4f8ef7; margin-bottom: 10px; font-weight: 600;">⏱️ Duration: ${phase.duration}</p>
                <div style="margin-top: 15px;">
                    <h4 style="color: #fff; margin-bottom: 10px;">Topics to Cover:</h4>
                    <ul style="list-style: none; padding: 0;">
                        ${phase.topics.map(topic => `
                            <li style="margin-bottom: 8px; padding-left: 20px; position: relative; color: #ccc;">
                                <span style="position: absolute; left: 0; color: #4f8ef7;">•</span>
                                ${topic}
                            </li>
                        `).join('')}
                    </ul>
                </div>
                <span class="status ${idx === 0 ? 'current' : 'locked'}">${idx === 0 ? 'Start Here' : 'Locked'}</span>
            </div>
        </div>
    `).join('');
}

/**
 * Go back to recommendations section
 */
function goToRecommendations() {
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });
    
    // Show recommendations section
    const recommendationSection = document.getElementById('recommendation');
    if (recommendationSection) {
        recommendationSection.classList.add('active');
    }
    
    // Update navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    const recommendationNavItem = document.querySelector('.nav-item[data-section="recommendation"]') || document.querySelector('.nav-item[onclick*="recommendation"]');
    if (recommendationNavItem) {
        recommendationNavItem.classList.add('active');
    }
    
    // Hide back button
    document.getElementById('backToRecommendationsBtn').style.display = 'none';
}

/**
 * Display career recommendations
 */
function displayRecommendations(recommendations) {
    const container = document.getElementById('career-cards-container') || document.querySelector('#recommendation .stats-grid');
    if (!container) return;

    const normalized = (recommendations || []).slice(0, 3).map(rec => ({
        career_name: rec.career_name || rec.path_name || 'Career Path',
        match_score: rec.match_score || 0,
        reason: rec.reason || rec.recommendation_reason || '',
        required_skills_to_improve: rec.required_skills_to_improve || []
    }));

    window.careerRecommendations = normalized;
    selectedCareerName = '';

    if (!normalized.length) {
        container.innerHTML = `<div class="stat-card"><div class="stat-info"><h3>No recommendations available</h3><p>Please upload your resume to generate recommendations.</p></div></div>`;
        return;
    }

    container.innerHTML = normalized.map((rec, idx) => `
        <div class="stat-card" data-career="${rec.career_name}" onclick="selectCareerCard(this)" style="cursor:pointer;">
            <div class="stat-icon">💻</div>
            <div class="stat-info">
                <h3>${rec.career_name}</h3>
                <p class="stat-value">${rec.match_score}%</p>
                <span class="stat-label">Match Score</span>
                <p style="margin-top:8px;color:#ccc;">${rec.reason}</p>
                <p style="margin-top:8px;color:#9fb3c8;">Skills to improve: ${(rec.required_skills_to_improve || []).join(', ') || 'N/A'}</p>
            </div>
        </div>
    `).join('');

    const existingBtn = document.getElementById('viewRoadmapBtn');
    if (!existingBtn) {
        container.insertAdjacentHTML('afterend', `
            <div style="text-align:center; margin-top:20px;">
                <button id="viewRoadmapBtn" class="btn-primary" onclick="viewSelectedRoadmap()">View My Roadmap</button>
            </div>
        `);
    }
}

let selectedCareerName = '';
function selectCareerCard(card) {
    document.querySelectorAll('#recommendation .stat-card').forEach(c => c.style.outline = 'none');
    card.style.outline = '2px solid #4f8ef7';
    selectedCareerName = card.getAttribute('data-career') || '';
    
    // Navigate to roadmap section and display the roadmap
    if (selectedCareerName) {
        showCareerRoadmap(selectedCareerName);
    }
}

async function viewSelectedRoadmap() {
    if (!selectedCareerName) {
        showNotification('Please select a career role first', 'warning');
        return;
    }
    try {
        const response = await api.generateRoadmap(null, selectedCareerName);
        if (response.success && response.data) {
            const milestones = response.data.milestones || [];
            displayRoadmapMilestones(milestones);
            const container = document.querySelector('#roadmap .section-header');
            if (container) {
                const existingBtn = document.getElementById('downloadRoadmapBtn');
                if (!existingBtn) {
                    container.insertAdjacentHTML('beforeend', `
                        <div style="margin-top:12px;">
                            <button id="downloadRoadmapBtn" class="btn-primary" onclick="window.print()">Download Roadmap</button>
                        </div>
                    `);
                }
            }
            showSection('roadmap');
        } else {
            showNotification(response.message || 'Failed to generate roadmap', 'error');
        }
    } catch (error) {
        console.error('Error generating roadmap:', error);
        showNotification('Failed to generate roadmap', 'error');
    }
}

/**
 * Load roadmap
 */
async function loadRoadmap() {
    try {
        const response = await api.getRoadmapMilestones();
        if (response.success && response.data) {
            displayRoadmapMilestones(response.data);
        }
        
        // Load progress
        const progressResponse = await api.getRoadmapProgress();
        if (progressResponse.success && progressResponse.data) {
            displayRoadmapProgress(progressResponse.data);
        }
    } catch (error) {
        console.error('Error loading roadmap:', error);
    }
}

/**
 * Display roadmap milestones
 */
function displayRoadmapMilestones(milestones) {
    const container = document.querySelector('#roadmap .activity-list');
    if (!container) return;
    
    container.innerHTML = milestones.map((milestone, index) => `
        <div class="activity-item">
            <div class="activity-icon">${index + 1}️⃣</div>
            <div class="activity-content">
                <p class="activity-title">${milestone.milestone_name}</p>
                <p class="activity-time">${milestone.milestone_description || ''}</p>
            </div>
        </div>
    `).join('');
}

/**
 * Display roadmap progress
 */
function displayRoadmapProgress(progress) {
    // Can be used to display progress bar or statistics
    console.log('Roadmap progress:', progress);
}

/**
 * Show notification message
 */
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.innerHTML = `
        <span class="notification-icon">${getNotificationIcon(type)}</span>
        <span class="notification-message">${message}</span>
        <span class="notification-close">&times;</span>
    `;
    
    // Add styles
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${getNotificationColor(type)};
        color: white;
        border-radius: 5px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        z-index: 10000;
        display: flex;
        align-items: center;
        gap: 10px;
        min-width: 300px;
    `;
    
    // Add to DOM
    document.body.appendChild(notification);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        notification.remove();
    }, 5000);
    
    // Close on click
    notification.querySelector('.notification-close').addEventListener('click', () => {
        notification.remove();
    });
}

/**
 * Get notification icon
 */
function getNotificationIcon(type) {
    const icons = {
        success: '✅',
        error: '❌',
        warning: '⚠️',
        info: 'ℹ️'
    };
    return icons[type] || icons.info;
}

/**
 * Get notification color
 */
function getNotificationColor(type) {
    const colors = {
        success: '#27ae60',
        error: '#e74c3c',
        warning: '#f39c12',
        info: '#3498db'
    };
    return colors[type] || colors.info;
}

/**
 * Enable edit mode for student info
 */
function enableEdit() {
    const inputs = document.querySelectorAll('.info-input');
    inputs.forEach(input => {
        input.disabled = false;
    });

}

/**
 * Close modal functions (from existing HTML)
 */
function closeStayUpdatedModal() {
    document.getElementById('stayUpdatedModal').classList.remove('active');
    document.body.style.overflow = 'auto';
}

function closeProjectModal() {
    document.getElementById('projectModal').classList.remove('active');
    document.body.style.overflow = 'auto';
    document.getElementById('projectTools').value = '';
    document.getElementById('projectDescription').value = '';
}

function closeCertificationModal() {
    document.getElementById('certificationModal').classList.remove('active');
    document.body.style.overflow = 'auto';
}

function closeProfileModal() {
    document.getElementById('profileModal').classList.remove('active');
    document.body.style.overflow = 'auto';
}

function closeSettingsModal() {
    document.getElementById('settingsModal').classList.remove('active');
    document.body.style.overflow = 'auto';
}

/**
 * Show stay updated popup
 */
function showStayUpdatedPopup() {
    document.getElementById('stayUpdatedModal').classList.add('active');
    document.body.style.overflow = 'hidden';
}

/**
 * Open project modal
 */
function openProjectModal() {
    const titleInput = document.getElementById('newProjectTitle');
    const title = titleInput.value.trim();
    
    if (!title) {
        showNotification('Please enter a project title first', 'error');
        return;
    }
    
    document.getElementById('projectModalSubtitle').textContent = `Project: ${title}`;
    document.getElementById('projectModal').classList.add('active');
    document.body.style.overflow = 'hidden';
}

/**
 * Save project
 */
async function saveProject() {
    const title = document.getElementById('newProjectTitle').value.trim();
    const tools = document.getElementById('projectTools').value.trim();
    const description = document.getElementById('projectDescription').value.trim();
    
    if (!tools || !description) {
        showNotification('Please fill in all fields', 'error');
        return;
    }
    
    try {
        const response = await api.addProject({
            project_title: title,
            project_description: description,
            tools_used: tools,
            project_status: 'planned'
        });
        
        if (response.success) {
            showNotification('Project saved successfully', 'success');
            closeProjectModal();
            // Reload projects
        } else {
            showNotification('Failed to save project', 'error');
        }
    } catch (error) {
        console.error('Error saving project:', error);
        showNotification('Failed to save project', 'error');
    }
}

/**
 * Handle project title key press
 */
function handleProjectTitleKeyPress(event) {
    if (event.key === 'Enter') {
        openProjectModal();
    }
}

/**
 * Add certification
 */
async function addCertification() {
    const title = document.getElementById('newCertificationTitle').value.trim();
    
    if (!title) {
        showNotification('Please enter certification name', 'error');
        return;
    }
    
    try {
        const response = await api.addCertification({
            certification_name: title
        });
        
        if (response.success) {
            showNotification('Certification added successfully', 'success');
            document.getElementById('newCertificationTitle').value = '';
        } else {
            showNotification('Failed to add certification', 'error');
        }
    } catch (error) {
        console.error('Error adding certification:', error);
        showNotification('Failed to add certification', 'error');
    }
}

/**
 * Handle certification key press
 */
function handleCertificationKeyPress(event) {
    if (event.key === 'Enter') {
        addCertification();
    }
}

/**
 * Add skill function
 */
function addSkill(type) {
    if (type === 'technical') {
        addTechnicalSkill();
    } else {
        addSoftSkill();
    }
}

/**
 * Add soft skill
 */
async function addSoftSkill() {
    const skillName = prompt('Enter soft skill name:');
    if (!skillName) return;
    
    const proficiency = prompt('Enter proficiency level (0-100):', '50');
    
    try {
        const response = await api.addSoftSkill({
            skill_name: skillName,
            skill_category: 'other',
            proficiency_level: parseInt(proficiency) || 50
        });
        
        if (response.success) {
            showNotification('Soft skill added successfully', 'success');
            await loadSkills();
        } else {
            showNotification(response.message || 'Failed to add skill', 'error');
        }
    } catch (error) {
        console.error('Error adding soft skill:', error);
        showNotification('Failed to add skill', 'error');
    }
}

/**
 * Save certification
 */
async function saveCertification() {
    const name = document.getElementById('newCertificationTitle').value.trim();
    const issuer = document.getElementById('certificationIssuer').value.trim();
    const date = document.getElementById('certificationDate').value;
    const certId = document.getElementById('certificationUrl').value.trim();
    
    if (!name) {
        showNotification('Certification name is required', 'error');
        return;
    }
    
    try {
        const response = await api.addCertification({
            certification_name: name,
            issuing_organization: issuer,
            date_obtained: date,
            credential_id: certId
        });
        
        if (response.success) {
            showNotification('Certification saved successfully', 'success');
            closeCertificationModal();
        } else {
            showNotification('Failed to save certification', 'error');
        }
    } catch (error) {
        console.error('Error saving certification:', error);
        showNotification('Failed to save certification', 'error');
    }
}

/**
 * Save settings
 */
function saveSettings() {
    showNotification('Settings saved successfully', 'success');
    closeSettingsModal();
}

/**
 * Handle code submission
 */
function handleCodeSubmission() {
    const codeInput = document.getElementById('code-input');
    const code = codeInput.value;
    const questionId = codeInput.getAttribute('data-question-id');

    if (!code.trim()) {
        alert('Please enter your code before submitting.');
        return;
    }

    const apiService = new APIService();
    apiService.submitCode(code, questionId)
        .then(response => {
            // Display the score, errors, and feedback
            const resultContainer = document.getElementById('result-container');
            resultContainer.innerHTML = `
                <h3>Results</h3>
                <p><strong>Score:</strong> ${response.score}</p>
                <p><strong>Feedback:</strong> ${response.feedback}</p>
                ${response.errors.length > 0 ? `<p><strong>Errors:</strong> ${response.errors.join('<br>')}</p>` : ''}
            `;
        })
        .catch(error => {
            alert(`Error submitting code: ${error.message}`);
        });
}

/**
 * Show career roadmap for a specific career
 */
async function showCareerRoadmap(careerName) {
    try {
        showNotification(`Loading roadmap for ${careerName}...`, 'info');
        
        // Try API first
        const response = await api.getCareerRoadmap(careerName);
        
        if (response.success && response.data) {
            displayCareerRoadmap(response.data, careerName);
            // Navigate to roadmap section after displaying the roadmap
            showSection('roadmap');
        } else {
            // Fallback to static roadmap data
            loadStaticRoadmap(careerName);
        }
    } catch (error) {
        console.error('Error loading career roadmap:', error);
        // Fallback to static roadmap data
        loadStaticRoadmap(careerName);
    }
}

/**
 * Load static roadmap data when API fails
 */
function loadStaticRoadmap(careerName) {
    try {
        // Static roadmap data for all 25 careers
        const staticRoadmaps = {
            "Software Developer": {
                title: "Software Developer Career Roadmap",
                description: "Complete roadmap to become a successful Software Developer",
                timeline: "12-18 months",
                difficulty: "Intermediate to Advanced",
                prerequisites: ["Basic computer knowledge", "Problem-solving skills", "Mathematics fundamentals"],
                sections: [
                    {
                        title: "Phase 1: Programming Fundamentals",
                        topics: [
                            {
                                name: "Choose Your Primary Language",
                                details: "Select Python, JavaScript, or Java based on your goals",
                                time_to_complete: "2-3 weeks",
                                difficulty: "Beginner",
                                resources: ["Python.org Tutorial", "Mozilla Developer Network", "Oracle Java Documentation"]
                            },
                            {
                                name: "Learn Core Programming Concepts",
                                details: "Variables, data types, control flow, functions, and basic OOP",
                                time_to_complete: "4-6 weeks",
                                difficulty: "Beginner",
                                resources: ["Codecademy", "freeCodeCamp", "Coursera Programming Courses"]
                            }
                        ]
                    },
                    {
                        title: "Phase 2: Data Structures & Algorithms",
                        topics: [
                            {
                                name: "Essential Data Structures",
                                details: "Arrays, linked lists, stacks, queues, trees, graphs",
                                time_to_complete: "6-8 weeks",
                                difficulty: "Intermediate",
                                resources: ["GeeksforGeeks", "LeetCode", "Data Structures Visualizations"]
                            }
                        ]
                    }
                ]
            },
            "Data Analyst": {
                title: "Data Analyst Career Roadmap",
                description: "Complete roadmap to become a successful Data Analyst",
                timeline: "6-12 months",
                difficulty: "Beginner to Intermediate",
                prerequisites: ["Basic math skills", "Analytical thinking", "Computer literacy"],
                sections: [
                    {
                        title: "Phase 1: Foundations",
                        topics: [
                            {
                                name: "Excel Mastery",
                                details: "Advanced Excel functions, pivot tables, data visualization",
                                time_to_complete: "4-6 weeks",
                                difficulty: "Beginner",
                                resources: ["Microsoft Excel Training", "Excel Easy", "YouTube Excel Tutorials"]
                            },
                            {
                                name: "SQL Fundamentals",
                                details: "Database queries, joins, aggregations, subqueries",
                                time_to_complete: "4-6 weeks",
                                difficulty: "Beginner",
                                resources: ["W3Schools SQL", "SQLBolt", "Mode Analytics SQL Tutorial"]
                            }
                        ]
                    },
                    {
                        title: "Phase 2: Data Analysis Tools",
                        topics: [
                            {
                                name: "Tableau/Power BI",
                                details: "Create dashboards, reports, and data visualizations",
                                time_to_complete: "6-8 weeks",
                                difficulty: "Intermediate",
                                resources: ["Tableau Public", "Power BI Desktop", "Data Visualization Tutorials"]
                            }
                        ]
                    }
                ]
            },
            "IT Support Specialist": {
                title: "IT Support Specialist Career Roadmap",
                description: "Complete roadmap to become a successful IT Support Specialist",
                timeline: "3-6 months",
                difficulty: "Beginner to Intermediate",
                prerequisites: ["Basic computer knowledge", "Problem-solving skills", "Communication skills"],
                sections: [
                    {
                        title: "Phase 1: IT Fundamentals",
                        topics: [
                            {
                                name: "Hardware & Software Basics",
                                details: "Computer components, operating systems, troubleshooting",
                                time_to_complete: "4-6 weeks",
                                difficulty: "Beginner",
                                resources: ["CompTIA A+ Study Guide", "Professor Messer", "ITF+ Certification"]
                            },
                            {
                                name: "Networking Fundamentals",
                                details: "TCP/IP, DNS, DHCP, basic network configuration",
                                time_to_complete: "4-6 weeks",
                                difficulty: "Beginner",
                                resources: ["CompTIA Network+", "Cisco Networking Academy", "Network+ Study Guide"]
                            }
                        ]
                    },
                    {
                        title: "Phase 2: Support Skills",
                        topics: [
                            {
                                name: "Customer Service & Communication",
                                details: "Help desk procedures, ticketing systems, user support",
                                time_to_complete: "3-4 weeks",
                                difficulty: "Beginner",
                                resources: ["ITIL Foundation", "Help Desk Institute", "Customer Service Training"]
                            }
                        ]
                    }
                ]
            },
            "QA Engineer": {
                title: "QA Engineer Career Roadmap",
                description: "Complete roadmap to become a successful QA Engineer",
                timeline: "6-9 months",
                difficulty: "Intermediate",
                prerequisites: ["Basic programming knowledge", "Attention to detail", "Analytical thinking"],
                sections: [
                    {
                        title: "Phase 1: Testing Fundamentals",
                        topics: [
                            {
                                name: "Software Testing Basics",
                                details: "Testing types, test planning, test cases, bug reporting",
                                time_to_complete: "4-6 weeks",
                                difficulty: "Beginner",
                                resources: ["ISTQB Foundation", "Software Testing Help", "Ministry of Testing"]
                            },
                            {
                                name: "Manual Testing Techniques",
                                details: "Black box, white box, gray box testing methodologies",
                                time_to_complete: "3-4 weeks",
                                difficulty: "Beginner",
                                resources: ["Guru99 Testing", "Testing Tutorials", "QA Forums"]
                            }
                        ]
                    },
                    {
                        title: "Phase 2: Test Automation",
                        topics: [
                            {
                                name: "Selenium WebDriver",
                                details: "Web automation, test scripts, framework design",
                                time_to_complete: "6-8 weeks",
                                difficulty: "Intermediate",
                                resources: ["Selenium Documentation", "TestNG Tutorial", "Automation Framework Guides"]
                            }
                        ]
                    }
                ]
            }
        };
        
        // Get the static roadmap for the requested career
        const roadmap = staticRoadmaps[careerName];
        
        if (roadmap) {
            displayCareerRoadmap(roadmap, careerName);
            showSection('roadmap');
            showNotification(`Roadmap loaded for ${careerName}`, 'success');
        } else {
            showNotification(`Roadmap not available for ${careerName}`, 'error');
        }
    } catch (error) {
        console.error('Error loading static roadmap:', error);
        showNotification('Failed to load roadmap', 'error');
    }
}

/**
 * Display career roadmap in a detailed view
 */
function displayCareerRoadmap(roadmap, careerName) {
    const contentDiv = document.querySelector('#roadmap .activity-list') || document.querySelector('#roadmap .recent-activity');
    if (!contentDiv) return;
    
    const sectionsHtml = roadmap.sections.map(section => `
        <div class="roadmap-section" style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 1px solid #0f3460;
            border-radius: 12px;
            padding: 25px;
            margin-bottom: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        ">
            <h3 style="color: #e94560; margin: 0 0 20px 0; font-size: 1.4em; border-left: 4px solid #e94560; padding-left: 15px;">
                ${section.title}
            </h3>
            <div class="topics-grid" style="display: grid; gap: 15px;">
                ${section.topics.map(topic => `
                    <div class="topic-card" style="
                        background: rgba(15, 52, 96, 0.3);
                        border: 1px solid #0f3460;
                        border-radius: 8px;
                        padding: 20px;
                        transition: all 0.3s ease;
                    " onmouseover="this.style.background='rgba(15, 52, 96, 0.5)'; this.style.transform='translateX(5px)'"
                       onmouseout="this.style.background='rgba(15, 52, 96, 0.3)'; this.style.transform='translateX(0)'">
                        <h4 style="color: #00d9ff; margin: 0 0 10px 0; font-size: 1.1em;">
                            <i class="fas fa-book" style="margin-right: 8px;"></i>${topic.name}
                        </h4>
                        <p style="color: #eaeaea; margin: 0 0 15px 0; line-height: 1.5;">
                            ${topic.details}
                        </p>
                        <div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 15px;">
                            <span style="
                                background: rgba(233, 69, 96, 0.2);
                                color: #e94560;
                                padding: 4px 12px;
                                border-radius: 15px;
                                font-size: 12px;
                                font-weight: bold;
                            ">
                                <i class="fas fa-clock"></i> ${topic.time_to_complete}
                            </span>
                            <span style="
                                background: rgba(0, 217, 255, 0.2);
                                color: #00d9ff;
                                padding: 4px 12px;
                                border-radius: 15px;
                                font-size: 12px;
                                font-weight: bold;
                            ">
                                <i class="fas fa-signal"></i> ${topic.difficulty}
                            </span>
                        </div>
                        <div style="margin-top: 15px;">
                            <p style="color: #ffd700; margin: 0 0 10px 0; font-size: 13px; font-weight: bold;">
                                <i class="fas fa-link"></i> Resources:
                            </p>
                            <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                                ${topic.resources.map(resource => `
                                    <span style="
                                        background: rgba(255, 215, 0, 0.1);
                                        color: #ffd700;
                                        padding: 3px 10px;
                                        border-radius: 12px;
                                        font-size: 11px;
                                        border: 1px solid rgba(255, 215, 0, 0.3);
                                    ">
                                        ${resource}
                                    </span>
                                `).join('')}
                            </div>
                        </div>
                    </div>
                `).join('')}
            </div>
        </div>
    `).join('');
    
    contentDiv.innerHTML = `
        <div class="roadmap-container" style="max-width: 1200px; margin: 0 auto;">
            <div class="roadmap-header" style="
                background: linear-gradient(135deg, #e94560 0%, #667eea 100%);
                border-radius: 15px;
                padding: 30px;
                margin-bottom: 30px;
                text-align: center;
                box-shadow: 0 8px 25px rgba(233, 69, 96, 0.3);
            ">
                <h2 style="color: white; margin: 0 0 15px 0; font-size: 2em;">
                    <i class="fas fa-route" style="margin-right: 15px;"></i>${roadmap.title}
                </h2>
                <p style="color: rgba(255,255,255,0.9); margin: 0 0 20px 0; font-size: 1.1em;">
                    ${roadmap.description}
                </p>
                <div style="display: flex; justify-content: center; gap: 30px; flex-wrap: wrap;">
                    <div style="text-align: center;">
                        <div style="color: white; font-size: 24px; font-weight: bold;">
                            <i class="fas fa-clock"></i> ${roadmap.timeline}
                        </div>
                        <div style="color: rgba(255,255,255,0.8); font-size: 14px;">Timeline</div>
                    </div>
                    <div style="text-align: center;">
                        <div style="color: white; font-size: 24px; font-weight: bold;">
                            <i class="fas fa-signal"></i> ${roadmap.difficulty}
                        </div>
                        <div style="color: rgba(255,255,255,0.8); font-size: 14px;">Difficulty</div>
                    </div>
                </div>
            </div>
            
            ${roadmap.prerequisites && roadmap.prerequisites.length > 0 ? `
                <div class="prerequisites-section" style="
                    background: rgba(255, 215, 0, 0.1);
                    border: 1px solid rgba(255, 215, 0, 0.3);
                    border-radius: 10px;
                    padding: 20px;
                    margin-bottom: 25px;
                ">
                    <h3 style="color: #ffd700; margin: 0 0 15px 0;">
                        <i class="fas fa-graduation-cap"></i> Prerequisites
                    </h3>
                    <div style="display: flex; flex-wrap: wrap; gap: 10px;">
                        ${roadmap.prerequisites.map(prereq => `
                            <span style="
                                background: rgba(255, 215, 0, 0.2);
                                color: #ffd700;
                                padding: 8px 15px;
                                border-radius: 20px;
                                font-size: 14px;
                            ">
                                ${prereq}
                            </span>
                        `).join('')}
                    </div>
                </div>
            ` : ''}
            
            ${sectionsHtml}
            
            <div class="action-buttons" style="margin-top: 30px; text-align: center;">
                <button class="btn-secondary" onclick="showCareerRecommendationsFromAssessment()">
                    <i class="fas fa-arrow-left"></i> Back to Recommendations
                </button>
                <button class="btn-primary" onclick="downloadRoadmap('${careerName}', ${JSON.stringify(roadmap).replace(/"/g, '&quot;')})">
                    <i class="fas fa-download"></i> Download Roadmap
                </button>
                <button class="btn-primary" onclick="window.print()">
                    <i class="fas fa-print"></i> Print Roadmap
                </button>
            </div>
        </div>
    `;
    
    // Scroll to top of roadmap
    contentDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
    
    showNotification(`Roadmap loaded for ${careerName}`, 'success');
}

/**
 * Download career roadmap as JSON file
 */
function downloadRoadmap(careerName, roadmap) {
    try {
        // Create a clean roadmap object for download
        const roadmapData = {
            career_name: careerName,
            title: roadmap.title,
            description: roadmap.description,
            timeline: roadmap.timeline,
            difficulty: roadmap.difficulty,
            prerequisites: roadmap.prerequisites || [],
            sections: roadmap.sections.map(section => ({
                title: section.title,
                topics: section.topics.map(topic => ({
                    name: topic.name,
                    details: topic.details,
                    time_to_complete: topic.time_to_complete,
                    difficulty: topic.difficulty,
                    resources: topic.resources || []
                }))
            })),
            download_date: new Date().toISOString().split('T')[0]
        };
        
        // Create JSON string
        const jsonString = JSON.stringify(roadmapData, null, 2);
        
        // Create blob
        const blob = new Blob([jsonString], { type: 'application/json' });
        
        // Create download link
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `${careerName.replace(/\s+/g, '_')}_roadmap.json`;
        
        // Trigger download
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        // Clean up URL
        URL.revokeObjectURL(url);
        
        showNotification(`Roadmap for ${careerName} downloaded successfully!`, 'success');
    } catch (error) {
        console.error('Error downloading roadmap:', error);
        showNotification('Failed to download roadmap', 'error');
    }
}

/**
 * Logout function - clears token and redirects to index page
 */
function logout() {
    try {
        // Clear the JWT token from localStorage
        localStorage.removeItem('jwt_token');
        
        // Show notification that user is being logged out
        showNotification('Logging out...', 'info');
        
        // Redirect to index page after a short delay
        setTimeout(() => {
            window.location.href = '/index.html';
        }, 1000);
        
    } catch (error) {
        console.error('Error during logout:', error);
        // Even if there's an error, still redirect
        window.location.href = '/index.html';
    }
}

// Attach event listener to the Submit button (only if element exists)
document.addEventListener('DOMContentLoaded', function() {
    const submitButton = document.getElementById('submit-code-button');
    if (submitButton) {
        submitButton.addEventListener('click', handleCodeSubmission);
    }
});
