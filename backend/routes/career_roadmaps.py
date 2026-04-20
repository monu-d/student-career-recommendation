from flask import Blueprint, jsonify
import json
import re

career_roadmaps_bp = Blueprint('career_roadmaps', __name__)

# Comprehensive career roadmaps data based on user's detailed guidance
CAREER_ROADMAPS = {
    "Software Developer": {
        "title": "Software Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Software Developer",
        "timeline": "12-18 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Basic computer knowledge", "Problem-solving skills", "Mathematics fundamentals"],
        "sections": [
            {
                "title": "1. Core Programming Foundation",
                "topics": [
                    {
                        "name": "Learn One Core Language",
                        "details": "Master Python, Java, or C++ - focus on one language deeply",
                        "resources": ["Python Official Tutorial", "Java Documentation", "C++ Reference"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Master Data Structures & Algorithms",
                        "details": "arrays, linked lists, stacks, queues, trees, sorting, searching algorithms",
                        "resources": ["LeetCode", "GeeksforGeeks", "Algorithm Visualizer"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Study Databases",
                        "details": "SQL fundamentals, MongoDB basics, database design principles",
                        "resources": ["SQLBolt", "MongoDB University", "Database Design Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Project Development",
                "topics": [
                    {
                        "name": "Build Small Projects",
                        "details": "start with simple applications, gradually increase complexity",
                        "resources": ["Project Ideas", "GitHub Projects", "Code Repository"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Scale to Full Applications",
                        "details": "build complete applications with multiple features and components",
                        "resources": ["Full Stack Projects", "App Development Guide", "Software Architecture"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate to Advanced"
                    },
                    {
                        "name": "Learn System Design",
                        "details": "scalability principles, distributed systems, architectural patterns",
                        "resources": ["System Design Primer", "Architecture Patterns", "Scalability Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Frontend Developer": {
        "title": "Frontend Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Frontend Developer",
        "timeline": "8-12 months",
        "difficulty": "Beginner to Intermediate",
        "prerequisites": ["Basic computer knowledge", "Creative mindset", "Attention to detail"],
        "sections": [
            {
                "title": "1. Web Fundamentals",
                "topics": [
                    {
                        "name": "HTML, CSS, JavaScript Basics",
                        "details": "master the core web technologies - HTML structure, CSS styling, JavaScript programming",
                        "resources": ["MDN Web Docs", "JavaScript.info", "CSS Tricks"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Responsive Design & Accessibility",
                        "details": "mobile-friendly layouts, accessibility standards, inclusive design",
                        "resources": ["Responsive Design Guide", "Web Accessibility", "WCAG Guidelines"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Modern CSS Techniques",
                        "details": "Flexbox, Grid, animations, modern CSS features",
                        "resources": ["CSS Grid Guide", "Flexbox Tutorial", "CSS Animations"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    }
                ]
            },
            {
                "title": "2. Framework & Tools",
                "topics": [
                    {
                        "name": "JavaScript Frameworks",
                        "details": "React, Angular, Vue - choose one and master it",
                        "resources": ["React Documentation", "Angular Guide", "Vue Tutorial"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "State Management",
                        "details": "Redux, Context API, state management patterns",
                        "resources": ["Redux Documentation", "State Management Guide", "Context API Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Build Tools & Workflow",
                        "details": "npm, Webpack, Vite, modern development tools",
                        "resources": ["npm Documentation", "Webpack Guide", "Vite Tutorial"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Portfolio Development",
                "topics": [
                    {
                        "name": "Build Portfolio Websites",
                        "details": "create personal projects showcasing frontend skills",
                        "resources": ["Portfolio Ideas", "Project Showcase", "GitHub Pages"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "UI Projects",
                        "details": "design and implement user interfaces, focus on UX",
                        "resources": ["UI Design Guide", "UX Principles", "Design Systems"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Real-world Applications",
                        "details": "build complete applications with frontend focus",
                        "resources": ["Full Stack Projects", "Frontend Case Studies", "Industry Examples"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate to Advanced"
                    }
                ]
            }
        ]
    },
    "Backend Developer": {
        "title": "Backend Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Backend Developer",
        "timeline": "10-14 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming fundamentals", "Database knowledge", "System understanding"],
        "sections": [
            {
                "title": "1. Server-Side Development",
                "topics": [
                    {
                        "name": "Server-Side Language",
                        "details": "master Java, Python, or Node.js for backend development",
                        "resources": ["Spring Boot Tutorial", "Django Documentation", "Node.js Guide"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Databases",
                        "details": "MySQL, PostgreSQL, MongoDB - database design and optimization",
                        "resources": ["Database Design Guide", "SQL Tutorial", "MongoDB Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API Design",
                        "details": "REST, GraphQL, API architecture, authentication",
                        "resources": ["REST API Guide", "GraphQL Tutorial", "API Design Patterns"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Security & Deployment",
                "topics": [
                    {
                        "name": "Authentication & Security",
                        "details": "JWT, OAuth, encryption, secure coding practices",
                        "resources": ["Security Guide", "JWT Tutorial", "OWASP Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Cloud Deployment",
                        "details": "AWS, Azure, GCP - deploy applications to cloud platforms",
                        "resources": ["AWS Deployment Guide", "Azure Tutorial", "GCP Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Performance Optimization",
                        "details": "caching, load balancing, database optimization",
                        "resources": ["Performance Guide", "Caching Strategies", "Load Balancing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Full Stack Developer": {
        "title": "Full Stack Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Full Stack Developer",
        "timeline": "12-18 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming fundamentals", "Web development basics", "System understanding"],
        "sections": [
            {
                "title": "1. Combine Frontend & Backend Skills",
                "topics": [
                    {
                        "name": "Master Full Stack Technologies",
                        "details": "React + Node.js, Angular + Spring, Vue + Django",
                        "resources": ["Full Stack Tutorial", "MERN Stack Guide", "MEAN Stack Tutorial"],
                        "time_to_complete": "4-6 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Database Integration",
                        "details": "connect frontend to databases, handle data flow",
                        "resources": ["Database Integration Guide", "ORM Tutorial", "Data Flow Patterns"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API Development",
                        "details": "build and consume REST APIs, handle authentication",
                        "resources": ["API Development Guide", "RESTful Design", "Authentication Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. System Design & Architecture",
                "topics": [
                    {
                        "name": "System Design Principles",
                        "details": "scalability, reliability, distributed systems",
                        "resources": ["System Design Guide", "Architecture Patterns", "Scalability Principles"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Build Complete Apps",
                        "details": "end-to-end application development",
                        "resources": ["Full Stack Projects", "End-to-End Development", "Complete App Guide"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "DevOps Basics",
                        "details": "GitHub Actions, Docker, CI/CD pipelines",
                        "resources": ["DevOps Guide", "Docker Tutorial", "GitHub Actions"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Mobile App Developer": {
        "title": "Mobile App Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Mobile App Developer",
        "timeline": "8-14 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming basics", "Mobile app understanding", "UI/UX interest"],
        "sections": [
            {
                "title": "1. Platform Development",
                "topics": [
                    {
                        "name": "Android Development",
                        "details": "Java/Kotlin, Android Studio, SDK, Activity lifecycle",
                        "resources": ["Android Developer Documentation", "Kotlin Tutorial", "Android Studio Guide"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "iOS Development",
                        "details": "Swift, Xcode, iOS SDK, View Controllers",
                        "resources": ["Swift Documentation", "iOS Developer Library", "Xcode Tutorial"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Mobile UI/UX Design",
                        "details": "mobile design principles, user interface design",
                        "resources": ["Mobile UI Guide", "UX Design Principles", "Material Design"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    }
                ]
            },
            {
                "title": "2. Cross-Platform & Publishing",
                "topics": [
                    {
                        "name": "Cross-Platform Frameworks",
                        "details": "Flutter, React Native - build for both platforms",
                        "resources": ["Flutter Tutorial", "React Native Guide", "Cross-Platform Development"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "App Publishing",
                        "details": "Play Store, App Store - publish and manage apps",
                        "resources": ["App Publishing Guide", "Google Play Console", "App Store Connect"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "App Monetization",
                        "details": "in-app purchases, ads, subscription models",
                        "resources": ["App Monetization Guide", "Revenue Models", "App Marketing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Data Scientist": {
        "title": "Data Scientist Career Roadmap",
        "description": "Complete roadmap to become a successful Data Scientist",
        "timeline": "12-20 months",
        "difficulty": "Advanced",
        "prerequisites": ["Strong mathematics", "Programming proficiency", "Statistics knowledge"],
        "sections": [
            {
                "title": "1. Programming & Mathematics",
                "topics": [
                    {
                        "name": "Python, R for Data Analysis",
                        "details": "master data analysis libraries and tools",
                        "resources": ["Python Data Science Handbook", "R for Data Science", "Data Analysis Tutorial"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Statistics & Probability",
                        "details": "statistical concepts, probability theory, hypothesis testing",
                        "resources": ["Statistics Course", "Probability Theory", "Statistical Learning"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Linear Algebra",
                        "details": "vectors, matrices, eigenvalues, linear transformations",
                        "resources": ["Linear Algebra Course", "Khan Academy Linear Algebra", "3Blue1Brown"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Machine Learning & Visualization",
                "topics": [
                    {
                        "name": "Machine Learning",
                        "details": "scikit-learn, TensorFlow, PyTorch - ML algorithms and models",
                        "resources": ["Machine Learning Course", "Scikit-learn Guide", "TensorFlow Tutorial"],
                        "time_to_complete": "4-6 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Data Visualization",
                        "details": "Matplotlib, Power BI - create compelling visualizations",
                        "resources": ["Data Visualization Guide", "Matplotlib Tutorial", "Power BI Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Real-world Projects",
                        "details": "prediction models, dashboards, data analysis projects",
                        "resources": ["Data Science Projects", "Kaggle Competitions", "Project Ideas"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Data Analyst": {
        "title": "Data Analyst Career Roadmap",
        "description": "Complete roadmap to become a successful Data Analyst",
        "timeline": "8-12 months",
        "difficulty": "Beginner to Intermediate",
        "prerequisites": ["Basic data understanding", "Analytical thinking", "Business acumen"],
        "sections": [
            {
                "title": "1. Data Fundamentals",
                "topics": [
                    {
                        "name": "SQL for Queries",
                        "details": "master SQL for data extraction and manipulation",
                        "resources": ["SQL Tutorial", "Advanced SQL", "Database for Data Analysis"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Excel/Google Sheets",
                        "details": "spreadsheet functions, data analysis in spreadsheets",
                        "resources": ["Excel Tutorial", "Google Sheets Guide", "Spreadsheet Functions"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Basic Statistics",
                        "details": "statistical concepts, descriptive statistics, basic analysis",
                        "resources": ["Statistics Basics", "Data Analysis Fundamentals", "Statistical Concepts"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    }
                ]
            },
            {
                "title": "2. Visualization & Reporting",
                "topics": [
                    {
                        "name": "Visualization Tools",
                        "details": "Tableau, Power BI - create dashboards and reports",
                        "resources": ["Tableau Tutorial", "Power BI Guide", "Visualization Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Business Reporting",
                        "details": "create business reports, present data insights",
                        "resources": ["Business Reporting Guide", "Data Storytelling", "Report Design"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Business Case Projects",
                        "details": "real-world business analysis projects",
                        "resources": ["Business Analysis Projects", "Case Studies", "Industry Examples"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Data Engineer": {
        "title": "Data Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful Data Engineer",
        "timeline": "10-16 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming skills", "Database knowledge", "System understanding"],
        "sections": [
            {
                "title": "1. Programming & Big Data",
                "topics": [
                    {
                        "name": "Python/Scala for Pipelines",
                        "details": "master programming languages for data processing",
                        "resources": ["Python Data Engineering", "Scala Tutorial", "Data Pipeline Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Databases + Big Data",
                        "details": "Hadoop, Spark - big data processing frameworks",
                        "resources": ["Hadoop Tutorial", "Spark Documentation", "Big Data Guide"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "ETL Tools",
                        "details": "Airflow, Kafka - data pipeline orchestration",
                        "resources": ["Airflow Tutorial", "Kafka Guide", "ETL Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Cloud & Pipeline Development",
                "topics": [
                    {
                        "name": "Cloud Data Services",
                        "details": "AWS Redshift, GCP BigQuery - cloud data platforms",
                        "resources": ["AWS Data Services", "Google Cloud Data", "Azure Data Platform"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Build Scalable Data Pipelines",
                        "details": "design and implement scalable data processing pipelines",
                        "resources": ["Data Pipeline Guide", "Scalable Architecture", "Pipeline Design"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Data Quality & Monitoring",
                        "details": "ensure data quality, monitor pipeline performance",
                        "resources": ["Data Quality Guide", "Pipeline Monitoring", "Quality Assurance"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "BI Developer": {
        "title": "BI Developer Career Roadmap",
        "description": "Complete roadmap to become a successful BI Developer",
        "timeline": "8-12 months",
        "difficulty": "Beginner to Intermediate",
        "prerequisites": ["Basic data understanding", "Analytical thinking", "Business acumen"],
        "sections": [
            {
                "title": "1. Data & SQL Fundamentals",
                "topics": [
                    {
                        "name": "SQL + Data Modeling",
                        "details": "advanced SQL, database design, dimensional modeling",
                        "resources": ["Advanced SQL", "Data Modeling Guide", "Dimensional Modeling"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "BI Tools",
                        "details": "Power BI, Tableau - master BI platforms",
                        "resources": ["Power BI Tutorial", "Tableau Guide", "BI Tool Comparison"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Dashboard Design Principles",
                        "details": "effective dashboard design, user experience",
                        "resources": ["Dashboard Design Guide", "UI/UX for BI", "Visualization Principles"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced BI Development",
                "topics": [
                    {
                        "name": "Reporting Automation",
                        "details": "automate report generation and distribution",
                        "resources": ["Automation Guide", "Report Automation", "Scheduled Reports"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Business Case Projects",
                        "details": "real-world BI projects and case studies",
                        "resources": ["BI Case Studies", "Business Projects", "Industry Examples"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Performance Optimization",
                        "details": "optimize BI solutions for performance",
                        "resources": ["Performance Tuning", "BI Optimization", "Query Optimization"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Cloud Architect": {
        "title": "Cloud Architect Career Roadmap",
        "description": "Complete roadmap to become a successful Cloud Architect",
        "timeline": "12-18 months",
        "difficulty": "Advanced",
        "prerequisites": ["System administration", "Networking knowledge", "Security basics"],
        "sections": [
            {
                "title": "1. Foundation Skills",
                "topics": [
                    {
                        "name": "Networking & OS Basics",
                        "details": "TCP/IP, DNS, routing, Linux/Windows fundamentals",
                        "resources": ["Networking Fundamentals", "Linux Administration", "Windows Server"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cloud Platforms",
                        "details": "AWS, Azure, GCP - master major cloud platforms",
                        "resources": ["AWS Solutions Architect", "Azure Architecture", "GCP Cloud Architect"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Virtualization & Containerization",
                        "details": "Docker, Kubernetes - container orchestration",
                        "resources": ["Docker Tutorial", "Kubernetes Guide", "Container Orchestration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced Cloud Architecture",
                "topics": [
                    {
                        "name": "CI/CD Pipelines",
                        "details": "build automated deployment pipelines",
                        "resources": ["CI/CD Guide", "Jenkins Tutorial", "GitHub Actions"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Design Scalable Cloud Solutions",
                        "details": "architecture patterns, scalability, reliability",
                        "resources": ["Cloud Architecture Patterns", "Scalable Design", "Well-Architected Framework"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Cloud Security & Compliance",
                        "details": "security best practices, compliance frameworks",
                        "resources": ["Cloud Security Guide", "Compliance Frameworks", "Security Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "DevOps Engineer": {
        "title": "DevOps Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful DevOps Engineer",
        "timeline": "12-16 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming skills", "System administration", "Automation mindset"],
        "sections": [
            {
                "title": "1. Automation & Scripting",
                "topics": [
                    {
                        "name": "Scripting",
                        "details": "Python, Bash - automation scripting",
                        "resources": ["Python Scripting", "Bash Scripting", "Automation Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "CI/CD Tools",
                        "details": "Jenkins, GitHub Actions - continuous integration/deployment",
                        "resources": ["Jenkins Tutorial", "GitHub Actions Guide", "CI/CD Pipeline"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Docker & Kubernetes",
                        "details": "containerization and orchestration",
                        "resources": ["Docker Tutorial", "Kubernetes Guide", "Container Orchestration"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Cloud & Infrastructure",
                "topics": [
                    {
                        "name": "Cloud Platforms",
                        "details": "AWS, Azure, GCP - cloud services",
                        "resources": ["Cloud Platforms Guide", "AWS Services", "Azure Services"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Infrastructure as Code",
                        "details": "Terraform - infrastructure automation",
                        "resources": ["Terraform Tutorial", "IaC Guide", "Infrastructure Automation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Monitoring & Logging",
                        "details": "system monitoring, log management",
                        "resources": ["Monitoring Guide", "Logging Best Practices", "Observability"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Systems Administrator": {
        "title": "Systems Administrator Career Roadmap",
        "description": "Complete roadmap to become a successful Systems Administrator",
        "timeline": "8-12 months",
        "difficulty": "Intermediate",
        "prerequisites": ["Basic computer knowledge", "Problem-solving skills", "Attention to detail"],
        "sections": [
            {
                "title": "1. Operating Systems",
                "topics": [
                    {
                        "name": "OS Management",
                        "details": "Linux, Windows - system administration",
                        "resources": ["Linux Administration", "Windows Server", "OS Management"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Networking Basics",
                        "details": "TCP/IP, DNS, DHCP - network fundamentals",
                        "resources": ["Networking Basics", "TCP/IP Guide", "Network Administration"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Server Setup & Monitoring",
                        "details": "server configuration, performance monitoring",
                        "resources": ["Server Setup Guide", "Monitoring Tools", "Server Administration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Security & Maintenance",
                "topics": [
                    {
                        "name": "Security Patches & Backups",
                        "details": "system updates, backup strategies",
                        "resources": ["Security Patching", "Backup Strategies", "System Maintenance"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Troubleshooting IT Infrastructure",
                        "details": "problem diagnosis, system troubleshooting",
                        "resources": ["Troubleshooting Guide", "IT Support", "Problem Solving"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Automation & Scripting",
                        "details": "automate routine tasks, scripting",
                        "resources": ["Automation Guide", "Scripting Tutorial", "Task Automation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Network Engineer": {
        "title": "Network Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful Network Engineer",
        "timeline": "10-14 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Basic networking knowledge", "Technical aptitude", "Problem-solving skills"],
        "sections": [
            {
                "title": "1. Network Fundamentals",
                "topics": [
                    {
                        "name": "Networking Protocols",
                        "details": "TCP/IP, DNS, routing - core protocols",
                        "resources": ["TCP/IP Guide", "DNS Tutorial", "Routing Protocols"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Switches, Routers, Firewalls",
                        "details": "network hardware configuration",
                        "resources": ["Network Hardware Guide", "Cisco Configuration", "Firewall Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Design & Optimization",
                        "details": "network topology, performance optimization",
                        "resources": ["Network Design Guide", "Network Optimization", "Topology Planning"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "2. Network Security & Monitoring",
                "topics": [
                    {
                        "name": "Security & Monitoring Tools",
                        "details": "network security, monitoring systems",
                        "resources": ["Network Security Guide", "Monitoring Tools", "Security Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Certifications",
                        "details": "CCNA, CCNP - network certifications",
                        "resources": ["CCNA Study Guide", "CCNP Certification", "Network Certifications"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Advanced Network Technologies",
                        "details": "SDN, cloud networking, advanced protocols",
                        "resources": ["SDN Guide", "Cloud Networking", "Advanced Protocols"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Cybersecurity Analyst": {
        "title": "Cybersecurity Analyst Career Roadmap",
        "description": "Complete roadmap to become a successful Cybersecurity Analyst",
        "timeline": "10-16 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Networking knowledge", "System administration", "Analytical skills"],
        "sections": [
            {
                "title": "1. Security Fundamentals",
                "topics": [
                    {
                        "name": "Networking & OS Fundamentals",
                        "details": "network protocols, operating systems",
                        "resources": ["Network Security Basics", "OS Security", "Security Fundamentals"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Security Basics",
                        "details": "firewalls, encryption, security principles",
                        "resources": ["Security Basics Guide", "Encryption Tutorial", "Security Principles"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Threat Detection Tools",
                        "details": "SIEM, intrusion detection, security monitoring",
                        "resources": ["Threat Detection Guide", "SIEM Tutorial", "Security Monitoring"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Incident Response & Certification",
                "topics": [
                    {
                        "name": "Incident Response",
                        "details": "security incident handling, forensics",
                        "resources": ["Incident Response Guide", "Digital Forensics", "Security Incident Handling"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Certifications",
                        "details": "CompTIA Security+ - security certification",
                        "resources": ["Security+ Study Guide", "CompTIA Security+", "Security Certifications"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Security Analysis",
                        "details": "vulnerability assessment, security analysis",
                        "resources": ["Security Analysis Guide", "Vulnerability Assessment", "Security Testing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Ethical Hacker": {
        "title": "Ethical Hacker Career Roadmap",
        "description": "Complete roadmap to become a successful Ethical Hacker",
        "timeline": "12-18 months",
        "difficulty": "Advanced",
        "prerequisites": ["Strong networking", "Linux knowledge", "Security understanding"],
        "sections": [
            {
                "title": "1. Penetration Testing Fundamentals",
                "topics": [
                    {
                        "name": "Networking + Linux Basics",
                        "details": "network protocols, Linux administration",
                        "resources": ["Linux Security", "Network Penetration Testing", "Ethical Hacking Basics"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Vulnerability Testing Tools",
                        "details": "Metasploit, Burp Suite - penetration testing tools",
                        "resources": ["Metasploit Tutorial", "Burp Suite Guide", "Penetration Testing Tools"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Secure Coding Practices",
                        "details": "secure programming, vulnerability prevention",
                        "resources": ["Secure Coding Guide", "OWASP Security", "Secure Programming"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced Penetration Testing",
                "topics": [
                    {
                        "name": "Capture-the-Flag Challenges",
                        "details": "practical security challenges, CTF competitions",
                        "resources": ["CTF Challenges", "Security Competitions", "Practical Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "CEH Certification",
                        "details": "Certified Ethical Hacker certification",
                        "resources": ["CEH Study Guide", "Ethical Hacking Certification", "Security Certifications"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Advanced Penetration Testing",
                        "details": "advanced exploitation techniques, post-exploitation",
                        "resources": ["Advanced Penetration Testing", "Exploitation Techniques", "Post-Exploitation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Security Engineer": {
        "title": "Security Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful Security Engineer",
        "timeline": "12-18 months",
        "difficulty": "Advanced",
        "prerequisites": ["Programming skills", "System administration", "Security knowledge"],
        "sections": [
            {
                "title": "1. Security Foundations",
                "topics": [
                    {
                        "name": "Encryption & Secure Protocols",
                        "details": "cryptography, secure communication protocols",
                        "resources": ["Cryptography Guide", "Secure Protocols", "Encryption Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Firewalls, IDS/IPS Systems",
                        "details": "network security, intrusion detection systems",
                        "resources": ["Firewall Administration", "IDS/IPS Guide", "Network Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Secure Software Development",
                        "details": "secure coding, application security",
                        "resources": ["Secure Development Guide", "Application Security", "Secure Coding"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced Security Engineering",
                "topics": [
                    {
                        "name": "Compliance Frameworks",
                        "details": "regulatory compliance, security standards",
                        "resources": ["Compliance Guide", "Security Standards", "Regulatory Frameworks"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Automation",
                        "details": "automated security processes, security orchestration",
                        "resources": ["Security Automation Guide", "SOAR Platforms", "Security Orchestration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Architecture",
                        "details": "security design, zero trust architecture",
                        "resources": ["Security Architecture Guide", "Zero Trust Model", "Security Design"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Information Security Manager": {
        "title": "Information Security Manager Career Roadmap",
        "description": "Complete roadmap to become a successful Information Security Manager",
        "timeline": "14-20 months",
        "difficulty": "Advanced",
        "prerequisites": ["Security experience", "Management skills", "Business acumen"],
        "sections": [
            {
                "title": "1. Security Management",
                "topics": [
                    {
                        "name": "Security Policies & Governance",
                        "details": "security policies, governance frameworks",
                        "resources": ["Security Governance Guide", "Policy Development", "Security Frameworks"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Risk Management",
                        "details": "security risk assessment, risk treatment",
                        "resources": ["Risk Management Guide", "Security Risk Assessment", "Risk Framework"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Compliance (ISO, GDPR)",
                        "details": "compliance frameworks, regulatory requirements",
                        "resources": ["Compliance Guide", "ISO Standards", "GDPR Compliance"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "2. Leadership & Strategy",
                "topics": [
                    {
                        "name": "Leadership & Communication",
                        "details": "security leadership, stakeholder communication",
                        "resources": ["Security Leadership Guide", "Management Skills", "Communication"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Oversee Organizational Security Strategy",
                        "details": "strategic security planning, organizational security",
                        "resources": ["Security Strategy Guide", "Strategic Planning", "Organizational Security"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Program Management",
                        "details": "security program development, team management",
                        "resources": ["Security Program Guide", "Team Management", "Program Development"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "AI/ML Engineer": {
        "title": "AI/ML Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful AI/ML Engineer",
        "timeline": "14-20 months",
        "difficulty": "Advanced",
        "prerequisites": ["Strong mathematics", "Programming proficiency", "Statistics knowledge"],
        "sections": [
            {
                "title": "1. Machine Learning Foundations",
                "topics": [
                    {
                        "name": "Python + ML Libraries",
                        "details": "TensorFlow, PyTorch - ML frameworks",
                        "resources": ["TensorFlow Tutorial", "PyTorch Guide", "ML Libraries"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Math (Linear Algebra, Probability)",
                        "details": "mathematical foundations for machine learning",
                        "resources": ["Linear Algebra Course", "Probability Theory", "Mathematics for ML"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Deep Learning Models",
                        "details": "neural networks, deep learning architectures",
                        "resources": ["Deep Learning Guide", "Neural Networks Tutorial", "Deep Learning Book"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "2. Specialized AI Applications",
                "topics": [
                    {
                        "name": "NLP & Computer Vision",
                        "details": "natural language processing, computer vision",
                        "resources": ["NLP Tutorial", "Computer Vision Guide", "AI Applications"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Deploy ML Models on Cloud",
                        "details": "ML deployment, cloud ML services",
                        "resources": ["ML Deployment Guide", "Cloud ML Services", "Model Deployment"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "ML Engineering & MLOps",
                        "details": "ML operations, model lifecycle management",
                        "resources": ["MLOps Guide", "ML Engineering", "Model Lifecycle"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Blockchain Developer": {
        "title": "Blockchain Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Blockchain Developer",
        "timeline": "12-18 months",
        "difficulty": "Advanced",
        "prerequisites": ["Strong programming", "Cryptography basics", "Distributed systems"],
        "sections": [
            {
                "title": "1. Blockchain Fundamentals",
                "topics": [
                    {
                        "name": "Basics of Cryptography",
                        "details": "encryption, digital signatures, cryptographic principles",
                        "resources": ["Cryptography Guide", "Encryption Tutorial", "Digital Signatures"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Smart Contracts (Solidity)",
                        "details": "smart contract development, Solidity programming",
                        "resources": ["Solidity Tutorial", "Smart Contract Guide", "Ethereum Development"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Ethereum, Hyperledger",
                        "details": "blockchain platforms, distributed ledger technology",
                        "resources": ["Ethereum Guide", "Hyperledger Tutorial", "Blockchain Platforms"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced Blockchain Development",
                "topics": [
                    {
                        "name": "DApps Development",
                        "details": "decentralized applications, blockchain integration",
                        "resources": ["DApp Development Guide", "Decentralized Apps", "Blockchain Integration"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Blockchain Security",
                        "details": "smart contract security, blockchain security best practices",
                        "resources": ["Blockchain Security Guide", "Smart Contract Security", "Security Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "DeFi & Web3",
                        "details": "decentralized finance, Web3 development",
                        "resources": ["DeFi Guide", "Web3 Tutorial", "Decentralized Finance"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "AR/VR Developer": {
        "title": "AR/VR Developer Career Roadmap",
        "description": "Complete roadmap to become a successful AR/VR Developer",
        "timeline": "10-16 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["3D graphics knowledge", "Programming skills", "Game development basics"],
        "sections": [
            {
                "title": "1. AR/VR Fundamentals",
                "topics": [
                    {
                        "name": "Unity/Unreal Engine",
                        "details": "game engines for AR/VR development",
                        "resources": ["Unity Tutorial", "Unreal Engine Guide", "Game Development"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "3D Modeling Basics",
                        "details": "3D modeling, asset creation, 3D mathematics",
                        "resources": ["3D Modeling Guide", "3D Mathematics", "Asset Creation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "ARKit, ARCore",
                        "details": "mobile AR development, AR frameworks",
                        "resources": ["ARKit Tutorial", "ARCore Guide", "Mobile AR Development"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced AR/VR Development",
                "topics": [
                    {
                        "name": "VR Hardware Integration",
                        "details": "VR headsets, controllers, hardware integration",
                        "resources": ["VR Hardware Guide", "Headset Integration", "VR Controllers"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Build Immersive Experiences",
                        "details": "immersive design, user experience in AR/VR",
                        "resources": ["Immersive Design Guide", "AR/VR UX", "Experience Design"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Performance Optimization",
                        "details": "AR/VR performance, optimization techniques",
                        "resources": ["Performance Optimization", "AR/VR Performance", "Optimization Guide"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "IoT Engineer": {
        "title": "IoT Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful IoT Engineer",
        "timeline": "10-16 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Embedded systems", "Programming", "Networking knowledge"],
        "sections": [
            {
                "title": "1. IoT Fundamentals",
                "topics": [
                    {
                        "name": "Embedded Systems Basics",
                        "details": "microcontrollers, embedded programming",
                        "resources": ["Embedded Systems Guide", "Microcontroller Tutorial", "Embedded Programming"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "IoT Protocols (MQTT, CoAP)",
                        "details": "IoT communication protocols, messaging",
                        "resources": ["IoT Protocols Guide", "MQTT Tutorial", "CoAP Protocol"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Hardware (Arduino, Raspberry Pi)",
                        "details": "IoT hardware, sensor integration",
                        "resources": ["Arduino Tutorial", "Raspberry Pi Guide", "IoT Hardware"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced IoT Development",
                "topics": [
                    {
                        "name": "Cloud IoT Platforms",
                        "details": "AWS IoT, Azure IoT - cloud IoT services",
                        "resources": ["Cloud IoT Guide", "AWS IoT Core", "Azure IoT Hub"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Smart Device Projects",
                        "details": "IoT project development, smart device creation",
                        "resources": ["IoT Projects", "Smart Device Guide", "IoT Development"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "IoT Security & Scalability",
                        "details": "IoT security, scalable IoT solutions",
                        "resources": ["IoT Security Guide", "Scalable IoT", "IoT Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "IT Support Specialist": {
        "title": "IT Support Specialist Career Roadmap",
        "description": "Complete roadmap to become a successful IT Support Specialist",
        "timeline": "6-10 months",
        "difficulty": "Beginner to Intermediate",
        "prerequisites": ["Basic computer knowledge", "Problem-solving skills", "Customer service"],
        "sections": [
            {
                "title": "1. Technical Support Fundamentals",
                "topics": [
                    {
                        "name": "Hardware/Software Troubleshooting",
                        "details": "diagnose and resolve hardware/software issues",
                        "resources": ["Troubleshooting Guide", "Hardware Repair", "Software Issues"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "OS Installation & Maintenance",
                        "details": "install and maintain operating systems",
                        "resources": ["OS Installation Guide", "System Maintenance", "OS Management"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Networking Basics",
                        "details": "basic networking, connectivity issues",
                        "resources": ["Networking Basics", "Connectivity Guide", "Network Troubleshooting"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    }
                ]
            },
            {
                "title": "2. Support Operations",
                "topics": [
                    {
                        "name": "Ticketing Systems",
                        "details": "support ticket management, help desk operations",
                        "resources": ["Ticketing Systems Guide", "Help Desk Operations", "Support Management"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Customer Support Skills",
                        "details": "communication, problem-solving, customer service",
                        "resources": ["Customer Service Guide", "Support Skills", "Communication Training"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Remote Support",
                        "details": "remote assistance, remote desktop support",
                        "resources": ["Remote Support Guide", "Remote Desktop", "Remote Assistance"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    }
                ]
            }
        ]
    },
    "System Analyst": {
        "title": "System Analyst Career Roadmap",
        "description": "Complete roadmap to become a successful System Analyst",
        "timeline": "8-12 months",
        "difficulty": "Intermediate",
        "prerequisites": ["Business analysis", "Technical understanding", "Communication skills"],
        "sections": [
            {
                "title": "1. Business Analysis",
                "topics": [
                    {
                        "name": "Business Process Analysis",
                        "details": "analyze business processes, identify improvements",
                        "resources": ["Business Analysis Guide", "Process Analysis", "Business Improvement"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Requirements Gathering",
                        "details": "collect and document system requirements",
                        "resources": ["Requirements Guide", "Requirements Gathering", "Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Documentation & Modeling (UML)",
                        "details": "system documentation, UML modeling",
                        "resources": ["UML Tutorial", "Documentation Guide", "System Modeling"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. System Analysis & Design",
                "topics": [
                    {
                        "name": "Bridge Between Business & IT Teams",
                        "details": "facilitate communication between business and IT",
                        "resources": ["Business-IT Integration", "Stakeholder Management", "Communication"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Deliver System Specifications",
                        "details": "create detailed system specifications",
                        "resources": ["System Specifications", "Technical Documentation", "Specification Writing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "System Design & Architecture",
                        "details": "design system architecture, technical solutions",
                        "resources": ["System Design Guide", "Architecture Principles", "Technical Design"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Project Manager (IT)": {
        "title": "IT Project Manager Career Roadmap",
        "description": "Complete roadmap to become a successful IT Project Manager",
        "timeline": "10-16 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Technical background", "Leadership skills", "Business acumen"],
        "sections": [
            {
                "title": "1. Project Management Fundamentals",
                "topics": [
                    {
                        "name": "Project Planning & Scheduling",
                        "details": "project planning, timeline management, resource allocation",
                        "resources": ["Project Planning Guide", "Scheduling Techniques", "Resource Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Agile/Scrum Methodologies",
                        "details": "agile frameworks, Scrum practices, sprint management",
                        "resources": ["Agile Guide", "Scrum Tutorial", "Agile Methodologies"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Communication & Leadership",
                        "details": "team leadership, stakeholder communication",
                        "resources": ["Leadership Guide", "Communication Skills", "Team Management"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Advanced Project Management",
                "topics": [
                    {
                        "name": "Risk Management",
                        "details": "project risk assessment, mitigation strategies",
                        "resources": ["Risk Management Guide", "Risk Assessment", "Mitigation Strategies"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Deliver Projects on Time",
                        "details": "project execution, timeline management, delivery",
                        "resources": ["Project Execution", "Timeline Management", "Project Delivery"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Quality Management",
                        "details": "project quality, process improvement, standards",
                        "resources": ["Quality Management Guide", "Process Improvement", "Quality Standards"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Product Manager (Tech)": {
        "title": "Tech Product Manager Career Roadmap",
        "description": "Complete roadmap to become a successful Tech Product Manager",
        "timeline": "12-18 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Technical understanding", "Business acumen", "User empathy"],
        "sections": [
            {
                "title": "1. Product Management Fundamentals",
                "topics": [
                    {
                        "name": "Market Research & Product Vision",
                        "details": "market analysis, product strategy, vision development",
                        "resources": ["Market Research Guide", "Product Strategy", "Vision Development"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Roadmap Planning",
                        "details": "product roadmap, feature prioritization, planning",
                        "resources": ["Roadmap Planning Guide", "Feature Prioritization", "Product Planning"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Collaboration with Engineering & Design",
                        "details": "cross-functional collaboration, team coordination",
                        "resources": ["Cross-functional Teams", "Engineering Collaboration", "Design Partnership"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Product Strategy & Execution",
                "topics": [
                    {
                        "name": "Metrics & Feedback Loops",
                        "details": "product metrics, user feedback, data-driven decisions",
                        "resources": ["Product Metrics Guide", "User Feedback", "Data-Driven Decisions"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Launch & Iterate Products",
                        "details": "product launches, iteration cycles, product improvement",
                        "resources": ["Product Launch Guide", "Iteration Strategy", "Product Improvement"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Product Leadership",
                        "details": "product team leadership, strategic thinking",
                        "resources": ["Product Leadership Guide", "Strategic Thinking", "Team Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    }
}

@career_roadmaps_bp.route('/<career_name>')
def get_career_roadmap(career_name):
    """Get detailed roadmap for a specific career"""
    try:
        # Normalize career name for matching
        normalized_name = career_name.replace('-', ' ').replace('_', ' ').title()
        
        # Try exact match first
        if normalized_name in CAREER_ROADMAPS:
            return jsonify({
                'success': True,
                'message': f'Roadmap found for {normalized_name}',
                'data': CAREER_ROADMAPS[normalized_name]
            })
        
        # Try partial match
        for key, roadmap in CAREER_ROADMAPS.items():
            if normalized_name.lower() in key.lower() or key.lower() in normalized_name.lower():
                return jsonify({
                    'success': True,
                    'message': f'Roadmap found for {key}',
                    'data': roadmap
                })
        
        return jsonify({
            'success': False,
            'message': f'No roadmap found for {career_name}'
        }), 404
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error retrieving roadmap: {str(e)}'
        }), 500

@career_roadmaps_bp.route('/list')
def list_career_roadmaps():
    """List all available career roadmaps"""
    try:
        roadmap_list = []
        for key, roadmap in CAREER_ROADMAPS.items():
            roadmap_list.append({
                'career_name': key,
                'title': roadmap['title'],
                'description': roadmap['description'],
                'timeline': roadmap['timeline'],
                'difficulty': roadmap['difficulty']
            })
        
        return jsonify({
            'success': True,
            'message': f'Found {len(roadmap_list)} career roadmaps',
            'data': roadmap_list
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error listing roadmaps: {str(e)}'
        }), 500
