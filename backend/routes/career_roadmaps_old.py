"""
Career Roadmaps Routes - Provides detailed learning roadmaps for different career paths
"""

from flask import Blueprint, jsonify
from utils import format_response

career_roadmaps_bp = Blueprint('career_roadmaps', __name__, url_prefix='/api/roadmaps')

# Comprehensive career roadmaps data
CAREER_ROADMAPS = {
    "Software Engineer": {
        "title": "Software Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful Software Engineer",
        "timeline": "12-18 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Basic programming knowledge", "Problem-solving skills", "Mathematics fundamentals"],
        "sections": [
            {
                "title": "1. Computer Science Fundamentals",
                "topics": [
                    {
                        "name": "Data Structures",
                        "details": "arrays, linked lists, stacks, queues, trees, graphs",
                        "resources": ["LeetCode Data Structures", "GeeksforGeeks", "Coursera Data Structures Course"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Algorithms", 
                        "details": "sorting, searching, recursion, dynamic programming",
                        "resources": ["Introduction to Algorithms (CLRS)", "Algorithms by Robert Sedgewick", "Khan Academy Algorithms"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Operating Systems Basics",
                        "details": "processes, threads, memory management",
                        "resources": ["Operating System Concepts", "Linux Kernel Development", "MIT OS Course"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Computer Networks",
                        "details": "TCP/IP, HTTP, DNS, routing",
                        "resources": ["Computer Networking: A Top-Down Approach", "Kurose & Ross", "Cisco Networking Academy"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Database Management Systems",
                        "details": "SQL, normalization, transactions",
                        "resources": ["Database System Concepts", "SQLBolt", "MongoDB University"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Programming Languages",
                "topics": [
                    {
                        "name": "Core Languages",
                        "details": "Python, Java, C++ (pick one deeply, know basics of others)",
                        "resources": ["Python.org Tutorial", "Oracle Java Tutorials", "LearnCpp.com"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Scripting Languages",
                        "details": "JavaScript, TypeScript",
                        "resources": ["JavaScript.info", "TypeScript Handbook", "FreeCodeCamp"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Specialized Languages",
                        "details": "Go, Rust, Kotlin, Swift (based on career goals)",
                        "resources": ["Go Tour", "Rust Book", "Kotlin Koans", "Swift.org"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Frontend Development",
                "topics": [
                    {
                        "name": "Web Fundamentals",
                        "details": "HTML, CSS, JavaScript",
                        "resources": ["MDN Web Docs", "CSS-Tricks", "JavaScript.info"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Responsive Design & Accessibility",
                        "details": "Mobile-first design, ARIA standards, WCAG guidelines",
                        "resources": ["A List Apart", "Web Accessibility Initiative", "Can I Use"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Frontend Frameworks",
                        "details": "React, Angular, Vue (choose one to master)",
                        "resources": ["React Documentation", "Angular Docs", "Vue.js Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "State Management",
                        "details": "Redux, Context API, MobX",
                        "resources": ["Redux Documentation", "React Context Docs", "MobX Docs"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "4. Backend Development",
                "topics": [
                    {
                        "name": "Server-side Programming",
                        "details": "Node.js, Django, Spring Boot",
                        "resources": ["Node.js Docs", "Django Tutorial", "Spring Boot Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Databases",
                        "details": "MySQL, PostgreSQL, MongoDB",
                        "resources": ["MySQL Tutorial", "PostgreSQL Docs", "MongoDB University"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API Design",
                        "details": "REST, GraphQL, gRPC",
                        "resources": ["REST API Tutorial", "GraphQL Documentation", "gRPC Docs"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Authentication & Authorization",
                        "details": "JWT, OAuth, SAML",
                        "resources": ["JWT.io", "OAuth 2.0 Docs", "Auth0 Documentation"],
                        "time_to_complete": "1 month",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "5. System Design & Architecture",
                "topics": [
                    {
                        "name": "Scalability & Performance",
                        "details": "caching, load balancing, horizontal scaling",
                        "resources": ["Designing Data-Intensive Applications", "System Design Primer", "High Scalability Blog"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Microservices Architecture",
                        "details": "Service decomposition, inter-service communication",
                        "resources": ["Microservices Patterns", "Building Microservices", "Netflix OSS"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Message Queues",
                        "details": "Kafka, RabbitMQ, AWS SQS",
                        "resources": ["Kafka Documentation", "RabbitMQ Tutorial", "AWS SQS Docs"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Design Patterns",
                        "details": "Singleton, Observer, Factory, Strategy patterns",
                        "resources": ["Design Patterns (Gang of Four)", "Refactoring.Guru", "SourceMaking"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "6. DevOps & Cloud",
                "topics": [
                    {
                        "name": "CI/CD Pipelines",
                        "details": "GitHub Actions, Jenkins, GitLab CI",
                        "resources": ["GitHub Actions Docs", "Jenkins Handbook", "GitLab CI Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cloud Platforms",
                        "details": "AWS, Azure, GCP (choose one to master)",
                        "resources": ["AWS Documentation", "Azure Docs", "Google Cloud Platform"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Containerization",
                        "details": "Docker, Kubernetes",
                        "resources": ["Docker Documentation", "Kubernetes Docs", "Docker & Kubernetes Book"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Infrastructure as Code",
                        "details": "Terraform, CloudFormation, Ansible",
                        "resources": ["Terraform Docs", "CloudFormation Guide", "Ansible Documentation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "7. Testing & Quality Assurance",
                "topics": [
                    {
                        "name": "Unit Testing",
                        "details": "JUnit, pytest, Jest",
                        "resources": ["Test-Driven Development", "JUnit 5 Tutorial", "Jest Documentation"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Integration Testing",
                        "details": "API testing, database testing",
                        "resources": ["Postman Tutorial", "Testing Best Practices", "Integration Testing Guide"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Performance Testing",
                        "details": "Load testing, stress testing",
                        "resources": ["JMeter Tutorial", "LoadRunner Guide", "Performance Testing Best Practices"],
                        "time_to_complete": "1 month",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "8. Soft Skills & Career Prep",
                "topics": [
                    {
                        "name": "Problem-Solving & Communication",
                        "details": "Technical communication, teamwork, problem decomposition",
                        "resources": ["Cracking the Coding Interview", "The Pragmatic Programmer", "Clean Code"],
                        "time_to_complete": "Ongoing",
                        "difficulty": "Beginner to Advanced"
                    },
                    {
                        "name": "GitHub Portfolio & Open Source",
                        "details": "Build portfolio, contribute to open source",
                        "resources": ["GitHub Guides", "First Contributions", "Open Source Guide"],
                        "time_to_complete": "Ongoing",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Resume Building & LinkedIn",
                        "details": "Professional branding, networking",
                        "resources": ["Resume Templates", "LinkedIn Optimization", "Personal Branding"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Interview Preparation",
                        "details": "DSA practice, system design interviews, behavioral questions",
                        "resources": ["LeetCode", "HackerRank", "System Design Interview", "Interview Cake"],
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
            {
                "title": "5. Design & User Experience",
                "topics": [
                    {
                        "name": "UI/UX Fundamentals",
                        "details": "design principles, user research, wireframing",
                        "resources": ["NN/g Group", "UX Design Principles", "Figma Design Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Responsive & Mobile-First Design",
                        "details": "media queries, mobile optimization, touch interactions",
                        "resources": ["Responsive Web Design", "Mobile First Design", "CSS Media Queries"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Accessibility (A11y)",
                        "details": "ARIA, screen readers, keyboard navigation",
                        "resources": ["Web Accessibility", "A11y Project", "WCAG Guidelines"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "6. Tools & Workflow",
                "topics": [
                    {
                        "name": "Version Control with Git",
                        "details": "branches, merging, pull requests, collaboration",
                        "resources": ["Git Documentation", "GitHub Guides", "Learn Git Branching"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Package Managers",
                        "details": "npm, yarn, package.json, dependencies",
                        "resources": ["npm Documentation", "Yarn Documentation", "Package Management Guide"],
                        "time_to_complete": "2 weeks",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Development Tools",
                        "details": "VS Code, Chrome DevTools, debugging",
                        "resources": ["VS Code Docs", "Chrome DevTools", "Frontend Tooling"],
                        "time_to_complete": "2 weeks",
                        "difficulty": "Beginner"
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
        "prerequisites": ["Programming fundamentals", "Data structures", "Basic networking"],
        "sections": [
            {
                "title": "1. Programming Languages & Paradigms",
                "topics": [
                    {
                        "name": "Server-side Languages",
                        "details": "Python, Java, Node.js, Go, Ruby",
                        "resources": ["Language Documentation", "Programming Paradigms", "Language Comparison"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Object-Oriented Programming",
                        "details": "classes, inheritance, polymorphism, design patterns",
                        "resources": ["Design Patterns", "OOP Principles", "Clean Code"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Functional Programming",
                        "details": "pure functions, immutability, higher-order functions",
                        "resources": ["Functional Programming Principles", "Haskell Tutorial", "Functional JavaScript"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "2. Database Systems",
                "topics": [
                    {
                        "name": "Relational Databases",
                        "details": "SQL, normalization, indexing, transactions",
                        "resources": ["SQL Tutorial", "Database Design", "PostgreSQL Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "NoSQL Databases",
                        "details": "MongoDB, Redis, Cassandra, DynamoDB",
                        "resources": ["MongoDB University", "Redis Documentation", "NoSQL Guide"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Database Design & Optimization",
                        "details": "query optimization, indexing strategies, caching",
                        "resources": ["Database Performance", "SQL Optimization", "Database Indexing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. API Development",
                "topics": [
                    {
                        "name": "RESTful APIs",
                        "details": "HTTP methods, status codes, API design principles",
                        "resources": ["REST API Design", "HTTP Documentation", "API Best Practices"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "GraphQL APIs",
                        "details": "schemas, resolvers, queries, mutations",
                        "resources": ["GraphQL Documentation", "Apollo GraphQL", "GraphQL Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API Documentation & Testing",
                        "details": "OpenAPI/Swagger, Postman, automated testing",
                        "resources": ["OpenAPI Specification", "Postman Tutorial", "API Testing Guide"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "4. System Architecture",
                "topics": [
                    {
                        "name": "Microservices Architecture",
                        "details": "service decomposition, communication patterns",
                        "resources": ["Microservices Patterns", "Building Microservices", "Distributed Systems"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Message Queues & Event Streaming",
                        "details": "Kafka, RabbitMQ, event-driven architecture",
                        "resources": ["Kafka Documentation", "RabbitMQ Tutorial", "Event-Driven Architecture"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Load Balancing & Scaling",
                        "details": "horizontal scaling, load balancers, auto-scaling",
                        "resources": ["Load Balancing Guide", "Cloud Scaling", "High Availability"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "5. Security & Authentication",
                "topics": [
                    {
                        "name": "Authentication & Authorization",
                        "details": "JWT, OAuth 2.0, SAML, session management",
                        "resources": ["JWT.io", "OAuth 2.0 Guide", "Security Best Practices"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Best Practices",
                        "details": "input validation, SQL injection, XSS, CSRF",
                        "resources": ["OWASP Top 10", "Web Security Guide", "Secure Coding"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Encryption & Data Protection",
                        "details": "encryption algorithms, data masking, GDPR compliance",
                        "resources": ["Cryptography Basics", "Data Protection Guide", "GDPR Compliance"],
                        "time_to_complete": "1 month",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "Full Stack Developer": {
        "title": "Full Stack Developer Career Roadmap",
        "description": "Complete roadmap to become a versatile Full Stack Developer",
        "timeline": "12-18 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming basics", "Web fundamentals", "Problem-solving skills"],
        "sections": [
            {
                "title": "1. Frontend Foundation",
                "topics": [
                    {
                        "name": "HTML5, CSS3, JavaScript",
                        "details": "semantic markup, responsive design, ES6+",
                        "resources": ["MDN Web Docs", "CSS Tricks", "JavaScript.info"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Frontend Framework",
                        "details": "React or Vue.js (choose one)",
                        "resources": ["React Documentation", "Vue.js Guide", "Frontend Framework Comparison"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "State Management & Routing",
                        "details": "Redux/Vuex, React Router/Vue Router",
                        "resources": ["Redux Documentation", "Vue Router Guide", "State Management Patterns"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Backend Development",
                "topics": [
                    {
                        "name": "Server-side Language",
                        "details": "Node.js, Python, or Java (choose one)",
                        "resources": ["Node.js Docs", "Python Tutorial", "Spring Boot Guide"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API Development",
                        "details": "RESTful APIs, GraphQL, authentication",
                        "resources": ["REST API Guide", "GraphQL Tutorial", "API Security"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Database Integration",
                        "details": "SQL and NoSQL databases, ORM/ODM",
                        "resources": ["Database Tutorial", "MongoDB Guide", "SQL Tutorial"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. DevOps & Deployment",
                "topics": [
                    {
                        "name": "Version Control & Collaboration",
                        "details": "Git, GitHub, branching strategies",
                        "resources": ["Git Documentation", "GitHub Guides", "Git Flow"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Containerization & Orchestration",
                        "details": "Docker, Docker Compose, Kubernetes basics",
                        "resources": ["Docker Documentation", "Kubernetes Tutorial", "Container Guide"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "CI/CD Pipelines",
                        "details": "GitHub Actions, automated testing, deployment",
                        "resources": ["GitHub Actions Guide", "CI/CD Tutorial", "Deployment Strategies"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "4. Cloud & Infrastructure",
                "topics": [
                    {
                        "name": "Cloud Platform Fundamentals",
                        "details": "AWS, Azure, or GCP (choose one)",
                        "resources": ["AWS Documentation", "Azure Docs", "Google Cloud Platform"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Infrastructure as Code",
                        "details": "Terraform, CloudFormation basics",
                        "resources": ["Terraform Documentation", "CloudFormation Guide", "IaC Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Monitoring & Logging",
                        "details": "application monitoring, log analysis",
                        "resources": ["Monitoring Guide", "Logging Best Practices", "APM Tools"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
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
        "prerequisites": ["Basic math skills", "Logical thinking", "Attention to detail"],
        "sections": [
            {
                "title": "1. Data Fundamentals",
                "topics": [
                    {
                        "name": "Statistics & Probability",
                        "details": "descriptive statistics, probability theory, hypothesis testing",
                        "resources": ["Statistics Course", "Probability Tutorial", "Khan Academy Statistics"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data Types & Structures",
                        "details": "structured vs unstructured data, data formats",
                        "resources": ["Data Types Guide", "Data Structure Tutorial", "Data Formats"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Data Collection Methods",
                        "details": "surveys, web scraping, API data extraction",
                        "resources": ["Data Collection Guide", "Web Scraping Tutorial", "API Documentation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Tools & Technologies",
                "topics": [
                    {
                        "name": "Excel for Data Analysis",
                        "details": "pivot tables, formulas, data visualization",
                        "resources": ["Excel Tutorial", "Advanced Excel", "Data Analysis in Excel"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "SQL for Data Analysis",
                        "details": "queries, joins, aggregations, window functions",
                        "resources": ["SQL Tutorial", "SQL for Data Analysis", "Advanced SQL"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Python for Data Analysis",
                        "details": "pandas, numpy, data manipulation",
                        "resources": ["Python Data Analysis", "Pandas Documentation", "NumPy Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Data Visualization",
                "topics": [
                    {
                        "name": "Visualization Principles",
                        "details": "chart selection, color theory, storytelling",
                        "resources": ["Data Visualization Guide", "Visualization Principles", "Storytelling with Data"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Visualization Tools",
                        "details": "Tableau, Power BI, matplotlib, seaborn",
                        "resources": ["Tableau Tutorial", "Power BI Guide", "Python Visualization"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Interactive Dashboards",
                        "details": "dashboard design, user interaction, real-time data",
                        "resources": ["Dashboard Design Guide", "Interactive Visualization", "Real-time Dashboards"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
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
        "prerequisites": ["System administration", "Networking basics", "Scripting skills"],
        "sections": [
            {
                "title": "1. Linux & System Administration",
                "topics": [
                    {
                        "name": "Linux Fundamentals",
                        "details": "command line, file system, process management",
                        "resources": ["Linux Tutorial", "Linux Command Line", "System Administration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Shell Scripting",
                        "details": "Bash scripting, automation, system utilities",
                        "resources": ["Bash Scripting Guide", "Shell Scripting Tutorial", "Linux Automation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Fundamentals",
                        "details": "TCP/IP, DNS, firewalls, network troubleshooting",
                        "resources": ["Networking Basics", "TCP/IP Guide", "Network Administration"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Containerization & Orchestration",
                "topics": [
                    {
                        "name": "Docker Fundamentals",
                        "details": "containers, images, Dockerfile, Docker Compose",
                        "resources": ["Docker Documentation", "Docker Tutorial", "Container Guide"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Kubernetes",
                        "details": "pods, services, deployments, scaling",
                        "resources": ["Kubernetes Documentation", "Kubernetes Tutorial", "K8s Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Container Security",
                        "details": "image scanning, runtime security, best practices",
                        "resources": ["Container Security Guide", "Docker Security", "Kubernetes Security"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. CI/CD & Automation",
                "topics": [
                    {
                        "name": "CI/CD Pipelines",
                        "details": "Jenkins, GitHub Actions, GitLab CI",
                        "resources": ["CI/CD Tutorial", "Jenkins Guide", "GitHub Actions Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Infrastructure as Code",
                        "details": "Terraform, Ansible, CloudFormation",
                        "resources": ["Terraform Documentation", "Ansible Guide", "IaC Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Configuration Management",
                        "details": "Ansible, Puppet, Chef",
                        "resources": ["Ansible Documentation", "Configuration Management", "DevOps Automation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "4. Cloud Platforms",
                "topics": [
                    {
                        "name": "AWS Fundamentals",
                        "details": "EC2, S3, RDS, VPC, IAM",
                        "resources": ["AWS Documentation", "AWS Tutorial", "Cloud Computing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cloud Architecture",
                        "details": "scalable architecture, high availability, disaster recovery",
                        "resources": ["Cloud Architecture Guide", "AWS Architecture", "Design Patterns"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Multi-Cloud Strategies",
                        "details": "AWS, Azure, GCP integration, cost optimization",
                        "resources": ["Multi-Cloud Guide", "Cloud Cost Optimization", "Cloud Strategy"],
                        "time_to_complete": "1-2 months",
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
                "title": "1. Mathematical Foundations",
                "topics": [
                    {
                        "name": "Linear Algebra",
                        "details": "vectors, matrices, eigenvalues, singular value decomposition",
                        "resources": ["Linear Algebra Course", "Khan Academy Linear Algebra", "3Blue1Brown Linear Algebra"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Calculus & Optimization",
                        "details": "derivatives, gradients, optimization algorithms",
                        "resources": ["Calculus Tutorial", "Optimization Methods", "Mathematics for ML"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Probability & Statistics",
                        "details": "probability distributions, statistical inference, hypothesis testing",
                        "resources": ["Probability Theory", "Statistics for ML", "Mathematical Statistics"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Programming & Tools",
                "topics": [
                    {
                        "name": "Python for Machine Learning",
                        "details": "NumPy, Pandas, Matplotlib, Scikit-learn",
                        "resources": ["Python ML Tutorial", "Scikit-learn Documentation", "Data Science Handbook"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Deep Learning Frameworks",
                        "details": "TensorFlow, PyTorch, Keras",
                        "resources": ["TensorFlow Tutorial", "PyTorch Documentation", "Deep Learning Book"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Data Engineering Tools",
                        "details": "SQL, Spark, Hadoop, data pipelines",
                        "resources": ["Data Engineering Guide", "Spark Tutorial", "Big Data Technologies"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Machine Learning Fundamentals",
                "topics": [
                    {
                        "name": "Supervised Learning",
                        "details": "classification, regression, decision trees, random forests",
                        "resources": ["Machine Learning Course", "Supervised Learning Guide", "ML Algorithms"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Unsupervised Learning",
                        "details": "clustering, dimensionality reduction, anomaly detection",
                        "resources": ["Unsupervised Learning", "Clustering Algorithms", "Dimensionality Reduction"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Model Evaluation & Validation",
                        "details": "cross-validation, metrics, hyperparameter tuning",
                        "resources": ["Model Evaluation", "ML Metrics", "Hyperparameter Tuning"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "4. Deep Learning & Neural Networks",
                "topics": [
                    {
                        "name": "Neural Network Fundamentals",
                        "details": "perceptrons, backpropagation, activation functions",
                        "resources": ["Neural Networks Tutorial", "Deep Learning Basics", "Backpropagation Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Convolutional Neural Networks",
                        "details": "CNNs, image classification, object detection",
                        "resources": ["CNN Tutorial", "Computer Vision", "Deep Learning for Vision"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Recurrent Neural Networks",
                        "details": "RNNs, LSTMs, GRUs, sequence modeling",
                        "resources": ["RNN Tutorial", "Sequence Modeling", "Time Series Analysis"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "5. Specialized AI Applications",
                "topics": [
                    {
                        "name": "Natural Language Processing",
                        "details": "text processing, sentiment analysis, transformers",
                        "resources": ["NLP Tutorial", "Transformers Guide", "Hugging Face"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Computer Vision",
                        "details": "image processing, object detection, segmentation",
                        "resources": ["Computer Vision Tutorial", "OpenCV Guide", "Vision Applications"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Reinforcement Learning",
                        "details": "Q-learning, policy gradients, deep RL",
                        "resources": ["Reinforcement Learning", "Deep RL", "RL Applications"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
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
    "Mobile App Developer": {
        "title": "Mobile App Developer Career Roadmap",
        "description": "Complete roadmap to become a successful Mobile App Developer",
        "timeline": "8-14 months",
        "difficulty": "Intermediate to Advanced",
        "prerequisites": ["Programming basics", "Mobile app understanding", "UI/UX interest"],
        "sections": [
            {
                "title": "1. Choose Your Platform",
                "topics": [
                    {
                        "name": "Android Development Fundamentals",
                        "details": "Java/Kotlin, Android Studio, SDK, Activity lifecycle",
                        "resources": ["Android Developer Documentation", "Kotlin Koans", "Android Tutorial"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "iOS Development Fundamentals",
                        "details": "Swift, Xcode, iOS SDK, View Controllers",
                        "resources": ["Swift Documentation", "iOS Developer Library", "Hacking with Swift"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cross-Platform Development",
                        "details": "React Native, Flutter, Xamarin basics",
                        "resources": ["React Native Docs", "Flutter Documentation", "Xamarin Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Mobile App Architecture",
                "topics": [
                    {
                        "name": "UI/UX Design for Mobile",
                        "details": "mobile design principles, responsive layouts, user experience",
                        "resources": ["Material Design", "Human Interface Guidelines", "Mobile UX Design"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Mobile Architecture Patterns",
                        "details": "MVC, MVP, MVVM, clean architecture",
                        "resources": ["Android Architecture Guide", "iOS Architecture Patterns", "Mobile Architecture"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "State Management",
                        "details": "Redux, MobX, Provider, local storage",
                        "resources": ["State Management Guide", "Mobile State Patterns", "Storage Solutions"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced Mobile Development",
                "topics": [
                    {
                        "name": "API Integration & Networking",
                        "details": "REST APIs, GraphQL, offline sync, background tasks",
                        "resources": ["Retrofit Documentation", "Alamofire Tutorial", "Mobile Networking"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Mobile Security",
                        "details": "encryption, authentication, secure storage, network security",
                        "resources": ["Mobile Security Guide", "OWASP Mobile Top 10", "Secure Coding"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "App Store Deployment & Marketing",
                        "details": "app submission, ASO, analytics, monetization",
                        "resources": ["App Store Guidelines", "Google Play Console", "App Marketing Guide"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner to Intermediate"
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
                "title": "1. Mathematical Foundations",
                "topics": [
                    {
                        "name": "Linear Algebra",
                        "details": "vectors, matrices, eigenvalues, linear transformations",
                        "resources": ["Linear Algebra Course", "Khan Academy Linear Algebra", "3Blue1Brown"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Calculus & Optimization",
                        "details": "derivatives, gradients, optimization algorithms",
                        "resources": ["Calculus Tutorial", "Optimization Methods", "Mathematics for ML"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Probability & Statistics",
                        "details": "probability distributions, statistical inference, hypothesis testing",
                        "resources": ["Statistics Course", "Probability Theory", "Statistical Learning"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Programming & Tools",
                "topics": [
                    {
                        "name": "Python for Data Science",
                        "details": "NumPy, Pandas, Matplotlib, Scikit-learn",
                        "resources": ["Python Data Science Handbook", "Scikit-learn Documentation", "Pandas Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "R Programming",
                        "details": "R basics, dplyr, ggplot2, statistical packages",
                        "resources": ["R for Data Science", "Advanced R", "R Documentation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "SQL & Database Skills",
                        "details": "complex queries, window functions, database optimization",
                        "resources": ["SQL Tutorial", "Advanced SQL", "Database for Data Science"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Machine Learning & AI",
                "topics": [
                    {
                        "name": "Supervised Learning",
                        "details": "classification, regression, ensemble methods, feature engineering",
                        "resources": ["Machine Learning Course", "Scikit-learn Guide", "Feature Engineering"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Unsupervised Learning",
                        "details": "clustering, dimensionality reduction, anomaly detection",
                        "resources": ["Unsupervised Learning Guide", "Clustering Algorithms", "PCA Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Deep Learning",
                        "details": "neural networks, CNNs, RNNs, transfer learning",
                        "resources": ["Deep Learning Book", "TensorFlow Tutorial", "PyTorch Documentation"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "4. Data Science Applications",
                "topics": [
                    {
                        "name": "Natural Language Processing",
                        "details": "text processing, sentiment analysis, transformers",
                        "resources": ["NLP Tutorial", "Hugging Face", "Text Processing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Computer Vision",
                        "details": "image processing, object detection, image classification",
                        "resources": ["Computer Vision Tutorial", "OpenCV Guide", "Vision Applications"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Time Series Analysis",
                        "details": "forecasting, seasonality, ARIMA, Prophet",
                        "resources": ["Time Series Analysis", "Forecasting Guide", "Time Series Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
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
                "title": "1. Data Fundamentals",
                "topics": [
                    {
                        "name": "Database Systems",
                        "details": "SQL, NoSQL, database design, indexing",
                        "resources": ["Database Design Tutorial", "NoSQL Guide", "SQL Optimization"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data Modeling",
                        "details": "ER diagrams, dimensional modeling, data warehousing",
                        "resources": ["Data Modeling Guide", "Data Warehouse Tutorial", "Kimball Methodology"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "ETL/ELT Processes",
                        "details": "extraction, transformation, loading, data pipelines",
                        "resources": ["ETL Tutorial", "Data Pipeline Guide", "Apache Airflow"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Big Data Technologies",
                "topics": [
                    {
                        "name": "Hadoop Ecosystem",
                        "details": "HDFS, MapReduce, YARN, Hadoop tools",
                        "resources": ["Hadoop Documentation", "Big Data Tutorial", "Hadoop Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Apache Spark",
                        "details": "Spark Core, Spark SQL, Spark Streaming, MLlib",
                        "resources": ["Spark Documentation", "Spark Tutorial", "Big Data with Spark"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Stream Processing",
                        "details": "Kafka, Kinesis, Flink, real-time data processing",
                        "resources": ["Kafka Documentation", "Stream Processing Guide", "Real-time Analytics"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. Cloud & Infrastructure",
                "topics": [
                    {
                        "name": "Cloud Data Services",
                        "details": "AWS, Azure, GCP data services, data lakes",
                        "resources": ["AWS Data Services", "Azure Data Platform", "Google Cloud Data"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Containerization & Orchestration",
                        "details": "Docker, Kubernetes, data pipelines in containers",
                        "resources": ["Docker for Data", "Kubernetes Tutorial", "Container Orchestration"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data Infrastructure",
                        "details": "data governance, data quality, monitoring",
                        "resources": ["Data Governance Guide", "Data Quality Tutorial", "Infrastructure Monitoring"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            }
        ]
    },
    "Business Intelligence Developer": {
        "title": "Business Intelligence Developer Career Roadmap",
        "description": "Complete roadmap to become a successful BI Developer",
        "timeline": "8-12 months",
        "difficulty": "Beginner to Intermediate",
        "prerequisites": ["Basic data understanding", "Analytical thinking", "Business acumen"],
        "sections": [
            {
                "title": "1. Data Fundamentals",
                "topics": [
                    {
                        "name": "SQL & Database Skills",
                        "details": "complex queries, joins, aggregations, window functions",
                        "resources": ["SQL Tutorial", "Advanced SQL", "Database for BI"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data Modeling for BI",
                        "details": "star schema, snowflake schema, dimensional modeling",
                        "resources": ["Data Modeling Guide", "BI Data Modeling", "Dimensional Modeling"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data Warehousing",
                        "details": "data warehouse concepts, ETL processes, data integration",
                        "resources": ["Data Warehouse Tutorial", "ETL for BI", "Data Integration Guide"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. BI Tools & Technologies",
                "topics": [
                    {
                        "name": "Tableau",
                        "details": "data visualization, dashboards, calculated fields",
                        "resources": ["Tableau Tutorial", "Tableau Documentation", "Visualization Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Power BI",
                        "details": "DAX, Power Query, data modeling, visualization",
                        "resources": ["Power BI Tutorial", "DAX Guide", "Power Query Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Excel for BI",
                        "details": "pivot tables, Power Pivot, advanced formulas, data analysis",
                        "resources": ["Excel BI Tutorial", "Advanced Excel", "Power Pivot Guide"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    }
                ]
            },
            {
                "title": "3. Advanced BI Skills",
                "topics": [
                    {
                        "name": "Business Analysis",
                        "details": "requirements gathering, stakeholder management, KPIs",
                        "resources": ["Business Analysis Guide", "KPI Tutorial", "Stakeholder Management"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Report Development",
                        "details": "interactive reports, automated reporting, performance optimization",
                        "resources": ["Report Design Guide", "Performance Tuning", "Automation Tools"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data Storytelling",
                        "details": "narrative techniques, visualization principles, presentation skills",
                        "resources": ["Data Storytelling Guide", "Visualization Principles", "Presentation Skills"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner to Intermediate"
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
                "title": "1. Cloud Fundamentals",
                "topics": [
                    {
                        "name": "Cloud Computing Concepts",
                        "details": "IaaS, PaaS, SaaS, cloud models, service models",
                        "resources": ["Cloud Computing Guide", "AWS Cloud Practitioner", "Cloud Fundamentals"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Multi-Cloud Strategy",
                        "details": "AWS, Azure, GCP comparison, hybrid cloud",
                        "resources": ["Multi-Cloud Guide", "Cloud Comparison", "Hybrid Cloud Architecture"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cloud Economics",
                        "details": "cost optimization, pricing models, financial operations",
                        "resources": ["Cloud Economics Guide", "Cost Optimization", "FinOps Tutorial"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Cloud Platforms Deep Dive",
                "topics": [
                    {
                        "name": "AWS Architecture",
                        "details": "EC2, S3, RDS, VPC, Lambda, architectural patterns",
                        "resources": ["AWS Solutions Architect", "Well-Architected Framework", "AWS Architecture"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Azure Architecture",
                        "details": "VMs, Storage, SQL, Networking, Azure Services",
                        "resources": ["Azure Architecture Guide", "Azure Solutions Architect", "Azure Documentation"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Google Cloud Platform",
                        "details": "Compute Engine, Cloud Storage, BigQuery, GKE",
                        "resources": ["GCP Architecture Guide", "Cloud Architect Certification", "GCP Documentation"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. Advanced Cloud Architecture",
                "topics": [
                    {
                        "name": "Cloud Security",
                        "details": "IAM, encryption, network security, compliance",
                        "resources": ["Cloud Security Guide", "AWS Security", "Azure Security Center"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Cloud Migration",
                        "details": "migration strategies, lift-and-shift, re-architecture",
                        "resources": ["Cloud Migration Guide", "Migration Strategies", "Cloud Adoption Framework"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Cloud Native Architecture",
                        "details": "microservices, containers, serverless, DevOps",
                        "resources": ["Cloud Native Guide", "Serverless Architecture", "Microservices on Cloud"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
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
                "title": "1. Operating Systems Fundamentals",
                "topics": [
                    {
                        "name": "Linux Administration",
                        "details": "command line, file system, process management, shell scripting",
                        "resources": ["Linux Administration Guide", "Linux Command Line", "Shell Scripting Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Windows Server Administration",
                        "details": "Active Directory, Group Policy, PowerShell, server roles",
                        "resources": ["Windows Server Guide", "PowerShell Tutorial", "Active Directory Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Fundamentals",
                        "details": "TCP/IP, DNS, DHCP, basic networking concepts",
                        "resources": ["Networking Basics", "TCP/IP Guide", "Network Administration"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    }
                ]
            },
            {
                "title": "2. System Management",
                "topics": [
                    {
                        "name": "User & Access Management",
                        "details": "user accounts, permissions, authentication, authorization",
                        "resources": ["Access Management Guide", "User Administration", "Security Best Practices"],
                        "time_to_complete": "1 month",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "System Monitoring & Maintenance",
                        "details": "performance monitoring, log analysis, backup strategies",
                        "resources": ["System Monitoring Guide", "Log Management", "Backup Strategies"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Automation & Scripting",
                        "details": "automation tools, scripting languages, configuration management",
                        "resources": ["Automation Guide", "Ansible Tutorial", "Configuration Management"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced System Administration",
                "topics": [
                    {
                        "name": "Virtualization",
                        "details": "VMware, Hyper-V, KVM, virtual machine management",
                        "resources": ["Virtualization Guide", "VMware Tutorial", "Hyper-V Documentation"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cloud Integration",
                        "details": "hybrid cloud, cloud services, migration to cloud",
                        "resources": ["Cloud Integration Guide", "Hybrid Cloud Tutorial", "Cloud Services"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Security & Compliance",
                        "details": "system hardening, security policies, compliance requirements",
                        "resources": ["System Security Guide", "Compliance Framework", "Security Best Practices"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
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
        "prerequisites": ["Basic networking knowledge", "Problem-solving skills", "Technical aptitude"],
        "sections": [
            {
                "title": "1. Networking Fundamentals",
                "topics": [
                    {
                        "name": "TCP/IP Protocol Suite",
                        "details": "OSI model, TCP/IP stack, IP addressing, subnetting",
                        "resources": ["TCP/IP Guide", "OSI Model Tutorial", "IP Addressing Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Hardware",
                        "details": "routers, switches, firewalls, network devices",
                        "resources": ["Network Hardware Guide", "Cisco Equipment", "Network Devices Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Protocols",
                        "details": "DNS, DHCP, HTTP/HTTPS, FTP, SSH, routing protocols",
                        "resources": ["Network Protocols Guide", "Protocol Analysis", "Routing Protocols"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Network Configuration & Management",
                "topics": [
                    {
                        "name": "Cisco IOS Configuration",
                        "details": "basic commands, interface configuration, VLAN setup",
                        "resources": ["Cisco IOS Guide", "Network Configuration", "VLAN Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Design",
                        "details": "topology design, network segmentation, redundancy",
                        "resources": ["Network Design Guide", "Network Topology", "Redundancy Planning"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Network Monitoring",
                        "details": "SNMP, NetFlow, network analysis tools, troubleshooting",
                        "resources": ["Network Monitoring Guide", "SNMP Tutorial", "Network Troubleshooting"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced Networking",
                "topics": [
                    {
                        "name": "Wireless Networking",
                        "details": "Wi-Fi standards, wireless security, network design",
                        "resources": ["Wireless Networking Guide", "Wi-Fi Standards", "Wireless Security"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Security",
                        "details": "firewalls, VPNs, intrusion detection, network hardening",
                        "resources": ["Network Security Guide", "Firewall Configuration", "VPN Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Cloud Networking",
                        "details": "VPC, cloud networking, SDN, network automation",
                        "resources": ["Cloud Networking Guide", "VPC Tutorial", "Software-Defined Networking"],
                        "time_to_complete": "2 months",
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
                        "name": "Information Security Principles",
                        "details": "CIA triad, risk management, security frameworks",
                        "resources": ["Security Fundamentals", "CIA Triad Guide", "Risk Management"],
                        "time_to_complete": "2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Network Security",
                        "details": "firewalls, IDS/IPS, network monitoring, traffic analysis",
                        "resources": ["Network Security Guide", "Firewall Administration", "IDS/IPS Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "System Security",
                        "details": "operating system security, access control, patch management",
                        "resources": ["System Security Guide", "Access Control Tutorial", "Patch Management"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Security Tools & Technologies",
                "topics": [
                    {
                        "name": "Security Information Management",
                        "details": "SIEM tools, log analysis, security monitoring",
                        "resources": ["SIEM Tutorial", "Log Analysis Guide", "Security Monitoring"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Vulnerability Assessment",
                        "details": "scanning tools, vulnerability management, penetration testing basics",
                        "resources": ["Vulnerability Assessment Guide", "Penetration Testing", "Security Scanning"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Incident Response",
                        "details": "incident handling, forensics, recovery procedures",
                        "resources": ["Incident Response Guide", "Digital Forensics", "Security Incident Handling"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. Advanced Security Topics",
                "topics": [
                    {
                        "name": "Threat Intelligence",
                        "details": "threat analysis, malware analysis, threat hunting",
                        "resources": ["Threat Intelligence Guide", "Malware Analysis", "Threat Hunting"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Compliance",
                        "details": "regulations, standards, audit procedures, documentation",
                        "resources": ["Security Compliance Guide", "Regulatory Standards", "Security Auditing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Security Architecture",
                        "details": "security design, zero trust, secure architecture principles",
                        "resources": ["Security Architecture Guide", "Zero Trust Model", "Secure Design"],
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
        "prerequisites": ["Strong networking", "System administration", "Security knowledge"],
        "sections": [
            {
                "title": "1. Hacking Fundamentals",
                "topics": [
                    {
                        "name": "Ethical Hacking Principles",
                        "details": "legal aspects, methodology, reconnaissance, reporting",
                        "resources": ["Ethical Hacking Guide", "Penetration Testing Methodology", "Security Testing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Network Hacking",
                        "details": "network scanning, enumeration, sniffing, spoofing",
                        "resources": ["Network Hacking Guide", "Penetration Testing Networks", "Network Security Testing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "System Hacking",
                        "details": "privilege escalation, password cracking, backdoors, rootkits",
                        "resources": ["System Hacking Guide", "Privilege Escalation", "Password Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "2. Advanced Penetration Testing",
                "topics": [
                    {
                        "name": "Web Application Hacking",
                        "details": "OWASP Top 10, SQL injection, XSS, CSRF, session hijacking",
                        "resources": ["Web Hacking Guide", "OWASP Top 10", "Web Application Security"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Wireless Hacking",
                        "details": "Wi-Fi security, WPA/WPA2 cracking, wireless attacks",
                        "resources": ["Wireless Hacking Guide", "Wi-Fi Security", "Wireless Attacks"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Social Engineering",
                        "details": "phishing, pretexting, physical security, human factors",
                        "resources": ["Social Engineering Guide", "Phishing Prevention", "Human Factor Security"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Specialized Security Testing",
                "topics": [
                    {
                        "name": "Mobile Hacking",
                        "details": "mobile app security, iOS/Android vulnerabilities, mobile malware",
                        "resources": ["Mobile Hacking Guide", "Mobile Security Testing", "App Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Cloud Security Testing",
                        "details": "cloud misconfigurations, API security, cloud penetration testing",
                        "resources": ["Cloud Security Testing", "Cloud Penetration Testing", "API Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Malware Analysis & Reverse Engineering",
                        "details": "static analysis, dynamic analysis, reverse engineering tools",
                        "resources": ["Malware Analysis Guide", "Reverse Engineering Tutorial", "Security Analysis"],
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
                "title": "1. Secure Development",
                "topics": [
                    {
                        "name": "Secure Coding Practices",
                        "details": "input validation, output encoding, error handling, secure APIs",
                        "resources": ["Secure Coding Guide", "OWASP Secure Coding", "Security Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Application Security",
                        "details": "SAST, DAST, security testing, vulnerability management",
                        "resources": ["Application Security Guide", "Security Testing Tools", "Vulnerability Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cryptography",
                        "details": "encryption algorithms, digital signatures, PKI, secure protocols",
                        "resources": ["Cryptography Guide", "Encryption Tutorial", "PKI Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "2. Security Infrastructure",
                "topics": [
                    {
                        "name": "Firewall & Network Security",
                        "details": "firewall configuration, VPN, DMZ, network segmentation",
                        "resources": ["Firewall Administration", "Network Security Design", "VPN Configuration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Identity & Access Management",
                        "details": "authentication, authorization, SSO, MFA, directory services",
                        "resources": ["IAM Guide", "Authentication Systems", "Access Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Security Monitoring",
                        "details": "SIEM, log management, threat detection, security analytics",
                        "resources": ["Security Monitoring Guide", "SIEM Implementation", "Threat Detection"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. Advanced Security Engineering",
                "topics": [
                    {
                        "name": "Cloud Security",
                        "details": "cloud security architecture, container security, DevSecOps",
                        "resources": ["Cloud Security Engineering", "Container Security", "DevSecOps Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Automation",
                        "details": "security orchestration, automated response, security scripting",
                        "resources": ["Security Automation Guide", "SOAR Platforms", "Security Scripting"],
                        "time_to_complete": "2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Architecture",
                        "details": "zero trust, secure design patterns, threat modeling",
                        "resources": ["Security Architecture Guide", "Zero Trust Implementation", "Threat Modeling"],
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
                "title": "1. Security Management Fundamentals",
                "topics": [
                    {
                        "name": "Security Governance",
                        "details": "policies, procedures, standards, security frameworks",
                        "resources": ["Security Governance Guide", "Policy Development", "Security Frameworks"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Risk Management",
                        "details": "risk assessment, risk treatment, business impact analysis",
                        "resources": ["Risk Management Guide", "Security Risk Assessment", "BIA Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Compliance & Auditing",
                        "details": "regulations, standards, audit procedures, reporting",
                        "resources": ["Compliance Guide", "Security Auditing", "Regulatory Requirements"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Security Program Management",
                "topics": [
                    {
                        "name": "Security Strategy & Planning",
                        "details": "security roadmap, budget planning, resource allocation",
                        "resources": ["Security Strategy Guide", "Security Planning", "Budget Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Operations Management",
                        "details": "SOC management, incident response, security monitoring",
                        "resources": ["SOC Management Guide", "Security Operations", "Incident Management"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Security Awareness & Training",
                        "details": "security awareness programs, training development, culture building",
                        "resources": ["Security Awareness Guide", "Training Programs", "Security Culture"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Leadership & Business Integration",
                "topics": [
                    {
                        "name": "Security Leadership",
                        "details": "team management, leadership skills, stakeholder communication",
                        "resources": ["Security Leadership Guide", "Management Skills", "Stakeholder Communication"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Business Integration",
                        "details": "security as business enabler, ROI, business alignment",
                        "resources": ["Business Security Integration", "Security ROI", "Business Alignment"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Emerging Technologies & Innovation",
                        "details": "AI in security, blockchain, quantum computing, future trends",
                        "resources": ["Emerging Security Tech", "AI Security", "Future Security Trends"],
                        "time_to_complete": "1-2 months",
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
                        "name": "Blockchain Technology",
                        "details": "distributed ledgers, consensus mechanisms, cryptography basics",
                        "resources": ["Blockchain Fundamentals", "Consensus Mechanisms", "Cryptography Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Smart Contracts",
                        "details": "contract development, Solidity basics, gas optimization",
                        "resources": ["Smart Contract Guide", "Solidity Documentation", "Gas Optimization"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Blockchain Platforms",
                        "details": "Ethereum, Bitcoin, Hyperledger, other platforms",
                        "resources": ["Ethereum Development", "Bitcoin Programming", "Hyperledger Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Development Tools & Frameworks",
                "topics": [
                    {
                        "name": "Development Environment",
                        "details": "Truffle, Hardhat, Remix, Ganache, testing frameworks",
                        "resources": ["Development Tools Guide", "Truffle Tutorial", "Testing Frameworks"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Web3.js & Frontend Integration",
                        "details": "Web3.js, ethers.js, DApp development, wallet integration",
                        "resources": ["Web3.js Guide", "DApp Development", "Wallet Integration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Blockchain Security",
                        "details": "security best practices, common vulnerabilities, auditing",
                        "resources": ["Blockchain Security Guide", "Smart Contract Security", "Security Auditing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "3. Advanced Blockchain Development",
                "topics": [
                    {
                        "name": "DeFi Development",
                        "details": "decentralized finance, protocols, liquidity, yield farming",
                        "resources": ["DeFi Development Guide", "DeFi Protocols", "Yield Farming Tutorial"],
                        "time_to_complete": "3-4 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "NFT & Digital Assets",
                        "details": "NFT standards, marketplace development, tokenization",
                        "resources": ["NFT Development Guide", "Digital Assets", "Marketplace Development"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Layer 2 & Scaling Solutions",
                        "details": "rollups, sidechains, state channels, scaling techniques",
                        "resources": ["Layer 2 Solutions", "Blockchain Scaling", "Rollup Technology"],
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
                        "name": "AR/VR Concepts",
                        "details": "immersive technologies, spatial computing, user experience",
                        "resources": ["AR/VR Fundamentals", "Spatial Computing", "Immersive Design"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "3D Mathematics & Graphics",
                        "details": "linear algebra, 3D transformations, rendering, shaders",
                        "resources": ["3D Mathematics", "Graphics Programming", "Shader Development"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Unity Engine",
                        "details": "Unity basics, C# scripting, Unity AR/VR packages",
                        "resources": ["Unity Tutorial", "Unity AR/VR", "C# for Unity"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. AR/VR Development Platforms",
                "topics": [
                    {
                        "name": "Augmented Reality Development",
                        "details": "ARCore, ARKit, Vuforia, AR development techniques",
                        "resources": ["AR Development Guide", "ARCore Tutorial", "ARKit Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Virtual Reality Development",
                        "details": "Oculus SDK, SteamVR, VR optimization, immersion techniques",
                        "resources": ["VR Development Guide", "Oculus SDK", "SteamVR Tutorial"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "WebXR & Browser-based AR/VR",
                        "details": "WebXR API, A-Frame, Babylon.js, web-based experiences",
                        "resources": ["WebXR Guide", "A-Frame Tutorial", "Babylon.js Documentation"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced AR/VR Development",
                "topics": [
                    {
                        "name": "Performance Optimization",
                        "details": "rendering optimization, memory management, frame rate",
                        "resources": ["Performance Optimization", "VR Performance", "Mobile AR Optimization"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "User Interface & Interaction",
                        "details": "3D UI design, interaction patterns, haptic feedback",
                        "resources": ["3D UI Design", "VR Interaction", "Haptic Feedback"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Multiplayer & Social AR/VR",
                        "details": "network programming, synchronization, social features",
                        "resources": ["Multiplayer VR", "Network Programming", "Social VR Development"],
                        "time_to_complete": "2-3 months",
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
                        "name": "IoT Architecture",
                        "details": "IoT layers, device connectivity, edge computing, cloud integration",
                        "resources": ["IoT Architecture Guide", "Edge Computing", "IoT Design Patterns"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Embedded Systems",
                        "details": "microcontrollers, sensors, actuators, embedded programming",
                        "resources": ["Embedded Systems Guide", "Arduino Tutorial", "Raspberry Pi Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Communication Protocols",
                        "details": "MQTT, CoAP, LoRaWAN, Zigbee, Bluetooth, WiFi",
                        "resources": ["IoT Protocols Guide", "MQTT Tutorial", "Wireless Protocols"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. IoT Development",
                "topics": [
                    {
                        "name": "Hardware Development",
                        "details": "circuit design, PCB development, sensor integration",
                        "resources": ["Hardware Design", "PCB Tutorial", "Sensor Integration"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Firmware Development",
                        "details": "C/C++ for embedded, RTOS, device drivers, low-level programming",
                        "resources": ["Firmware Development", "RTOS Tutorial", "Embedded C"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "IoT Platforms",
                        "details": "AWS IoT, Azure IoT, Google Cloud IoT, platform integration",
                        "resources": ["IoT Cloud Platforms", "AWS IoT Core", "Azure IoT Hub"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced IoT Engineering",
                "topics": [
                    {
                        "name": "IoT Security",
                        "details": "device security, encryption, secure boot, network security",
                        "resources": ["IoT Security Guide", "Device Security", "Embedded Security"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Data Analytics & ML",
                        "details": "IoT data processing, edge analytics, ML for IoT",
                        "resources": ["IoT Analytics", "Edge ML", "IoT Data Processing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "IoT System Integration",
                        "details": "system architecture, scalability, deployment, maintenance",
                        "resources": ["IoT System Design", "Scalable IoT", "IoT Deployment"],
                        "time_to_complete": "1-2 months",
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
                "title": "1. IT Fundamentals",
                "topics": [
                    {
                        "name": "Computer Hardware",
                        "details": "PC components, troubleshooting, hardware repair",
                        "resources": ["Hardware Guide", "PC Troubleshooting", "Computer Repair"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Operating Systems",
                        "details": "Windows, macOS, Linux basics, installation, configuration",
                        "resources": ["OS Guide", "Windows Administration", "Linux Basics"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Networking Basics",
                        "details": "TCP/IP, LAN/WAN, basic troubleshooting, connectivity",
                        "resources": ["Networking Basics", "Network Troubleshooting", "Connectivity Guide"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    }
                ]
            },
            {
                "title": "2. Support Skills & Tools",
                "topics": [
                    {
                        "name": "Help Desk Operations",
                        "details": "ticketing systems, escalation procedures, SLAs",
                        "resources": ["Help Desk Guide", "ITIL Foundation", "Support Procedures"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Remote Support",
                        "details": "remote desktop, VPN, remote troubleshooting tools",
                        "resources": ["Remote Support Guide", "Remote Desktop Tools", "VPN Tutorial"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Software Support",
                        "details": "application support, software installation, configuration",
                        "resources": ["Software Support Guide", "Application Troubleshooting", "Software Deployment"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    }
                ]
            },
            {
                "title": "3. Advanced Support Skills",
                "topics": [
                    {
                        "name": "Security Basics",
                        "details": "password management, basic security, user access",
                        "resources": ["Security Basics", "Password Management", "User Access Control"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Mobile Device Support",
                        "details": "smartphones, tablets, mobile device management",
                        "resources": ["Mobile Support Guide", "MDM Tutorial", "Device Management"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Customer Service Skills",
                        "details": "communication, problem-solving, documentation, training",
                        "resources": ["Customer Service Guide", "IT Communication", "Technical Training"],
                        "time_to_complete": "1 month",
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
                "title": "1. Business Analysis Fundamentals",
                "topics": [
                    {
                        "name": "Requirements Gathering",
                        "details": "stakeholder analysis, requirements elicitation, documentation",
                        "resources": ["Requirements Guide", "Stakeholder Analysis", "Business Analysis"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Business Process Analysis",
                        "details": "process mapping, workflow analysis, optimization",
                        "resources": ["Process Analysis Guide", "Workflow Design", "Business Process Modeling"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "System Design Principles",
                        "details": "system architecture, design patterns, integration",
                        "resources": ["System Design Guide", "Architecture Patterns", "System Integration"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Technical Analysis",
                "topics": [
                    {
                        "name": "Data Analysis",
                        "details": "data modeling, database design, data analysis techniques",
                        "resources": ["Data Analysis Guide", "Database Design", "Data Modeling"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "System Integration",
                        "details": "API integration, middleware, system connectivity",
                        "resources": ["System Integration Guide", "API Design", "Middleware Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Quality Assurance",
                        "details": "testing strategies, quality metrics, validation",
                        "resources": ["QA Guide", "Testing Strategies", "Quality Metrics"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced System Analysis",
                "topics": [
                    {
                        "name": "Project Management",
                        "details": "project planning, resource management, risk assessment",
                        "resources": ["Project Management Guide", "Resource Planning", "Risk Management"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Change Management",
                        "details": "change implementation, user training, adoption strategies",
                        "resources": ["Change Management Guide", "User Training", "Adoption Strategies"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Business Intelligence",
                        "details": "reporting, dashboards, KPIs, business analytics",
                        "resources": ["BI Guide", "Dashboard Design", "Business Analytics"],
                        "time_to_complete": "2 months",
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
                        "name": "Project Management Methodologies",
                        "details": "Waterfall, Agile, Scrum, Kanban, hybrid approaches",
                        "resources": ["PMI Guide", "Agile Methodology", "Scrum Guide"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Project Planning & Scheduling",
                        "details": "work breakdown structure, Gantt charts, critical path",
                        "resources": ["Project Planning Guide", "Scheduling Techniques", "WBS Tutorial"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Risk Management",
                        "details": "risk identification, mitigation strategies, contingency planning",
                        "resources": ["Risk Management Guide", "Project Risks", "Contingency Planning"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. IT Project Management",
                "topics": [
                    {
                        "name": "Software Project Management",
                        "details": "SDLC, agile development, sprint planning, retrospectives",
                        "resources": ["Software PM Guide", "Agile Development", "Sprint Planning"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Resource Management",
                        "details": "team building, resource allocation, performance management",
                        "resources": ["Resource Management Guide", "Team Building", "Performance Management"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Budget & Cost Management",
                        "details": "cost estimation, budget tracking, financial reporting",
                        "resources": ["Cost Management Guide", "Budget Planning", "Financial Reporting"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced Project Management",
                "topics": [
                    {
                        "name": "Stakeholder Management",
                        "details": "communication, expectation management, conflict resolution",
                        "resources": ["Stakeholder Management", "Communication Skills", "Conflict Resolution"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Quality Management",
                        "details": "quality planning, assurance, control, continuous improvement",
                        "resources": ["Quality Management Guide", "Quality Assurance", "Process Improvement"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Program & Portfolio Management",
                        "details": "multiple projects, strategic alignment, portfolio optimization",
                        "resources": ["Program Management", "Portfolio Management", "Strategic Alignment"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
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
                        "name": "Product Strategy & Vision",
                        "details": "market research, competitive analysis, product positioning",
                        "resources": ["Product Strategy Guide", "Market Research", "Competitive Analysis"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "User Research & Design",
                        "details": "user interviews, personas, journey mapping, usability testing",
                        "resources": ["User Research Guide", "UX Design", "Usability Testing"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Product Development Lifecycle",
                        "details": "ideation, validation, development, launch, iteration",
                        "resources": ["Product Development Guide", "Agile Product Management", "Product Launch"],
                        "time_to_complete": "2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "2. Technical Product Management",
                "topics": [
                    {
                        "name": "Technical Requirements",
                        "details": "specifications, technical debt, architecture understanding",
                        "resources": ["Technical Requirements", "Architecture Basics", "Technical Debt"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Data-Driven Product Management",
                        "details": "analytics, A/B testing, metrics, KPIs, product analytics",
                        "resources": ["Product Analytics", "A/B Testing Guide", "Product Metrics"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API & Platform Products",
                        "details": "API design, platform strategy, developer experience",
                        "resources": ["API Product Management", "Platform Strategy", "Developer Experience"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Advanced Product Management",
                "topics": [
                    {
                        "name": "Go-to-Market Strategy",
                        "details": "market entry, pricing, distribution, marketing strategy",
                        "resources": ["Go-to-Market Guide", "Product Pricing", "Market Strategy"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Product Leadership",
                        "details": "team leadership, stakeholder management, communication",
                        "resources": ["Product Leadership", "Team Management", "Executive Communication"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    },
                    {
                        "name": "Product Innovation",
                        "details": "innovation frameworks, emerging technologies, trend analysis",
                        "resources": ["Product Innovation", "Innovation Frameworks", "Technology Trends"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Advanced"
                    }
                ]
            }
        ]
    },
    "QA Engineer": {
        "title": "QA Engineer Career Roadmap",
        "description": "Complete roadmap to become a successful QA Engineer",
        "timeline": "8-12 months",
        "difficulty": "Beginner to Intermediate",
        "prerequisites": ["Basic programming knowledge", "Attention to detail", "Analytical thinking"],
        "sections": [
            {
                "title": "1. QA Fundamentals",
                "topics": [
                    {
                        "name": "Software Testing Basics",
                        "details": "testing principles, test types, quality assurance concepts",
                        "resources": ["Software Testing Guide", "QA Fundamentals", "ISTQB Foundation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Test Planning & Documentation",
                        "details": "test plans, test cases, test strategies, documentation",
                        "resources": ["Test Planning Guide", "Test Case Design", "QA Documentation"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Beginner to Intermediate"
                    },
                    {
                        "name": "Bug Tracking & Reporting",
                        "details": "bug tracking tools, defect reporting, communication",
                        "resources": ["Bug Tracking Guide", "JIRA Tutorial", "Defect Management"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    }
                ]
            },
            {
                "title": "2. Manual Testing",
                "topics": [
                    {
                        "name": "Functional Testing",
                        "details": "unit testing, integration testing, system testing",
                        "resources": ["Functional Testing Guide", "Test Design Techniques", "Testing Methodologies"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Usability & Accessibility Testing",
                        "details": "user experience testing, accessibility standards",
                        "resources": ["Usability Testing Guide", "Accessibility Testing", "WCAG Guidelines"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Cross-Browser & Mobile Testing",
                        "details": "browser compatibility, mobile testing, responsive design testing",
                        "resources": ["Cross-Browser Testing", "Mobile Testing Guide", "Responsive Testing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "3. Test Automation",
                "topics": [
                    {
                        "name": "Automation Fundamentals",
                        "details": "automation concepts, when to automate, tool selection",
                        "resources": ["Test Automation Guide", "Automation Strategy", "Tool Selection"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Selenium WebDriver",
                        "details": "Selenium basics, web element interaction, test scripts",
                        "resources": ["Selenium Tutorial", "WebDriver Guide", "Selenium Best Practices"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Test Frameworks",
                        "details": "TestNG, JUnit, PyTest, framework design patterns",
                        "resources": ["Test Framework Guide", "TestNG Tutorial", "PyTest Documentation"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    }
                ]
            },
            {
                "title": "4. Performance & API Testing",
                "topics": [
                    {
                        "name": "Performance Testing",
                        "details": "load testing, stress testing, performance metrics",
                        "resources": ["Performance Testing Guide", "JMeter Tutorial", "Load Testing Tools"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "API Testing",
                        "details": "REST API testing, Postman, API automation",
                        "resources": ["API Testing Guide", "Postman Tutorial", "REST API Testing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Security Testing Basics",
                        "details": "security testing concepts, vulnerability scanning",
                        "resources": ["Security Testing Guide", "OWASP Testing", "Security Fundamentals"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Advanced"
                    }
                ]
            },
            {
                "title": "5. CI/CD & DevOps Integration",
                "topics": [
                    {
                        "name": "CI/CD Pipeline Integration",
                        "details": "Jenkins, GitHub Actions, automated testing in pipelines",
                        "resources": ["CI/CD Guide", "Jenkins Tutorial", "GitHub Actions"],
                        "time_to_complete": "2-3 months",
                        "difficulty": "Intermediate"
                    },
                    {
                        "name": "Version Control for QA",
                        "details": "Git for test scripts, branching strategies, collaboration",
                        "resources": ["Git for QA", "Version Control Guide", "Git Collaboration"],
                        "time_to_complete": "1 month",
                        "difficulty": "Beginner"
                    },
                    {
                        "name": "Test Environment Management",
                        "details": "test environments, configuration management, deployment",
                        "resources": ["Test Environment Guide", "Environment Management", "Deployment Testing"],
                        "time_to_complete": "1-2 months",
                        "difficulty": "Intermediate"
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
        
        # Find matching roadmap
        roadmap = None
        for key, value in CAREER_ROADMAPS.items():
            if key.lower() == normalized_name.lower() or key.replace(' ', '').lower() == career_name.replace(' ', '').lower():
                roadmap = value
                break
        
        if not roadmap:
            return jsonify(format_response(False, f'Roadmap not found for career: {career_name}')), 404
        
        return jsonify(format_response(True, 'Career roadmap retrieved successfully', roadmap)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve roadmap: {str(e)}')), 500

@career_roadmaps_bp.route('/list')
def list_career_roadmaps():
    """List all available career roadmaps"""
    try:
        roadmap_list = []
        for career_name, roadmap_data in CAREER_ROADMAPS.items():
            roadmap_list.append({
                'career_name': career_name,
                'title': roadmap_data['title'],
                'timeline': roadmap_data['timeline'],
                'difficulty': roadmap_data['difficulty'],
                'description': roadmap_data['description']
            })
        
        return jsonify(format_response(True, 'Career roadmaps listed successfully', roadmap_list)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to list roadmaps: {str(e)}')), 500
