/**
 * API Service for PENGYPATH Frontend
 * Handles all communication with backend APIs
 */

const API_BASE_URL = 'https://student-career-recommendation.onrender.com/api';

class APIService {
    constructor() {
        this.token = localStorage.getItem('jwt_token');
        this.user = JSON.parse(localStorage.getItem('user') || 'null');
    }

    /**
     * Set authentication token
     */
    setToken(token) {
        this.token = token;
        localStorage.setItem('jwt_token', token);
    }

    /**
     * Set user data
     */
    setUser(user) {
        this.user = user;
        localStorage.setItem('user', JSON.stringify(user));
    }

    /**
     * Clear authentication data
     */
    clearAuth() {
        this.token = null;
        this.user = null;
        localStorage.removeItem('jwt_token');
        localStorage.removeItem('user');
    }

    /**
     * Get headers for API requests
     */
    getHeaders() {
        const headers = {
            'Content-Type': 'application/json'
        };
        
        if (this.token) {
            headers['Authorization'] = `Bearer ${this.token}`;
        }
        
        return headers;
    }

    /**
     * Generic API request method
     */
    async request(endpoint, options = {}) {
        const url = `${API_BASE_URL}${endpoint}`;
        const config = {
            ...options,
            headers: {
                ...this.getHeaders(),
                ...options.headers
            }
        };

        try {
            const response = await fetch(url, config);
            const data = await response.json();
            
            if (!response.ok && response.status !== 201) {
                throw new Error(data.message || 'API request failed');
            }
            
            return data;
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }

    /**
     * GET request
     */
    async get(endpoint) {
        return this.request(endpoint, { method: 'GET' });
    }

    /**
     * POST request
     */
    async post(endpoint, data) {
        return this.request(endpoint, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    }

    /**
     * PUT request
     */
    async put(endpoint, data) {
        return this.request(endpoint, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    }

    /**
     * DELETE request
     */
    async delete(endpoint) {
        return this.request(endpoint, { method: 'DELETE' });
    }

    // ==================== AUTHENTICATION ====================

    /**
     * Register new user
     */
    async register(userData) {
        return this.post('/auth/register', userData);
    }

    /**
     * Login user
     */
    async login(loginIdentifier, password) {
        const response = await this.post('/auth/login', {
            // backend expects snake_case key
            login_identifier: loginIdentifier,
            password
        });
        
        if (response.success && response.data.token) {
            this.setToken(response.data.token);
            this.setUser(response.data.user);
        }
        
        return response;
    }

    /**
     * Logout user
     */
    logout() {
        this.clearAuth();
        window.location.href = '../templates/index.html';
    }

    /**
     * Request password reset
     */
    async forgotPassword(email) {
        return this.post('/auth/forgot-password', { email });
    }

    /**
     * Reset password with token
     */
    async resetPassword(token, newPassword) {
        return this.post('/auth/reset-password', {
            token,
            new_password: newPassword
        });
    }

    /**
     * Send OTP for email verification
     */
    async sendOTP(email) {
        return this.post('/auth/send-otp', { email });
    }

    /**
     * Verify OTP code
     */
    async verifyOTP(email, otpCode) {
        return this.post('/auth/verify-otp', {
            email,
            otp_code: otpCode
        });
    }

    // ==================== STUDENT PROFILE ====================

    /**
     * Get student profile
     */
    async getStudentProfile() {
        return this.get('/student/profile');
    }

    /**
     * Update student profile
     */
    async updateStudentProfile(profileData) {
        return this.put('/student/profile', profileData);
    }

    /**
     * Get complete student info
     */
    async getStudentInfo() {
        return this.get('/student/info');
    }

    // ==================== SKILLS ====================

    /**
     * Get technical skills
     */
    async getTechnicalSkills() {
        return this.get('/skills/technical');
    }

    /**
     * Add technical skill
     */
    async addTechnicalSkill(skillData) {
        return this.post('/skills/technical', skillData);
    }

    /**
     * Update technical skill
     */
    async updateTechnicalSkill(skillId, skillData) {
        return this.put(`/skills/technical/${skillId}`, skillData);
    }

    /**
     * Delete technical skill
     */
    async deleteTechnicalSkill(skillId) {
        return this.delete(`/skills/technical/${skillId}`);
    }

    /**
     * Get soft skills
     */
    async getSoftSkills() {
        return this.get('/skills/soft');
    }

    /**
     * Add soft skill
     */
    async addSoftSkill(skillData) {
        return this.post('/skills/soft', skillData);
    }

    /**
     * Update soft skill
     */
    async updateSoftSkill(skillId, skillData) {
        return this.put(`/skills/soft/${skillId}`, skillData);
    }

    /**
     * Delete soft skill
     */
    async deleteSoftSkill(skillId) {
        return this.delete(`/skills/soft/${skillId}`);
    }

    /**
     * Get all skills
     */
    async getAllSkills() {
        return this.get('/skills/all');
    }

    // ==================== PROJECTS ====================

    /**
     * Get projects
     */
    async getProjects() {
        return this.get('/projects/list');
    }

    /**
     * Add project
     */
    async addProject(projectData) {
        return this.post('/projects/add', projectData);
    }

    /**
     * Update project
     */
    async updateProject(projectId, projectData) {
        return this.put(`/projects/${projectId}`, projectData);
    }

    /**
     * Delete project
     */
    async deleteProject(projectId) {
        return this.delete(`/projects/${projectId}`);
    }

    /**
     * Get certifications
     */
    async getCertifications() {
        return this.get('/projects/certifications/list');
    }

    /**
     * Add certification
     */
    async addCertification(certData) {
        return this.post('/projects/certifications/add', certData);
    }

    /**
     * Update certification
     */
    async updateCertification(certId, certData) {
        return this.put(`/projects/certifications/${certId}`, certData);
    }

    /**
     * Delete certification
     */
    async deleteCertification(certId) {
        return this.delete(`/projects/certifications/${certId}`);
    }

    // ==================== ASSESSMENT ====================

    /**
     * Get assessment types
     */
    async getAssessmentTypes() {
        return this.get('/assessment/types');
    }

    /**
     * Start assessment
     */
    async startAssessment(assessmentTypeId) {
        return this.post('/assessment/start', { assessment_type_id: assessmentTypeId });
    }

    /**
     * Submit assessment
     */
    async submitAssessment(resultId, score, maxScore = 100) {
        if (typeof score === 'object' && score !== null && !Array.isArray(score)) {
            return this.post('/assessment/submit', {
                session_id: resultId,
                answers: score
            });
        }
        return this.post('/assessment/submit', {
            result_id: resultId,
            score: score,
            max_score: maxScore
        });
    }

    /**
     * Get assessment results
     */
    async getAssessmentResults() {
        return this.get('/assessment/results');
    }

    /**
     * Get specific assessment result
     */
    async getAssessmentResult(resultId) {
        return this.get(`/assessment/results/${resultId}`);
    }

    /**
     * Get assessment summary
     */
    async getAssessmentSummary() {
        return this.get('/assessment/summary');
    }

    // ==================== RECOMMENDATIONS ====================

    /**
     * Generate career recommendations
     */
    async generateRecommendations() {
        return this.post('/recommendations/generate', {});
    }

    /**
     * Get career roadmap for a specific career
     */
    async getCareerRoadmap(careerName) {
        return this.get(`/roadmaps/${encodeURIComponent(careerName)}`);
    }

    /**
     * List all available career roadmaps
     */
    async listCareerRoadmaps() {
        return this.get('/roadmaps/list');
    }

    /**
     * Get recommendations
     */
    async getRecommendations() {
        return this.get('/recommendations/list');
    }

    /**
     * Toggle bookmark
     */
    async toggleBookmark(recommendationId) {
        return this.post(`/recommendations/bookmark/${recommendationId}`, {});
    }

    /**
     * Get bookmarked recommendations
     */
    async getBookmarkedRecommendations() {
        return this.get('/recommendations/bookmarked');
    }

    // ==================== ROADMAP ====================

    /**
     * Generate career roadmap
     */
    async generateRoadmap(careerPathId, selectedCareer = null) {
        return this.post('/roadmap/generate', { career_path_id: careerPathId, selected_career: selectedCareer });
    }

    /**
     * Get roadmap milestones
     */
    async getRoadmapMilestones() {
        return this.get('/roadmap/milestones');
    }

    /**
     * Complete milestone
     */
    async completeMilestone(milestoneId) {
        return this.post(`/roadmap/milestone/${milestoneId}/complete`, {});
    }

    /**
     * Start milestone
     */
    async startMilestone(milestoneId) {
        return this.post(`/roadmap/milestone/${milestoneId}/start`, {});
    }

    /**
     * Get roadmap progress
     */
    async getRoadmapProgress() {
        return this.get('/roadmap/progress');
    }

    /**
     * Get all career paths
     */
    async getAllCareerPaths() {
        return this.get('/roadmap/all-paths');
    }

    /**
     * Submit code for analysis
     * @param {string} code - The code to analyze
     * @param {number} questionId - The ID of the coding question (optional)
     * @returns {Promise<Object>} - Analysis result including score, errors, and feedback
     */
    async submitCode(code, questionId = null) {
        const payload = { code, question_id: questionId };
        return this.post('/coding/submit-code', payload);
    }
}

// Create global API service instance
const api = new APIService();
