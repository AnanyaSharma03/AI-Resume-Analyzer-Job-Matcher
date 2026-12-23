import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =========================================================
# SKILL DETECTION HELPER
# =========================================================

def skill_exists(text, skill):

    pattern = r"(?<!\w)" + re.escape(
        skill.lower()
    ) + r"(?!\w)"

    return re.search(
        pattern,
        text.lower()
    ) is not None


# =========================================================
# RESUME SECTION DETECTION
# =========================================================

def detect_sections(resume_text):

    sections = {
        "Summary": False,
        "Technical Skills": False,
        "Education": False,
        "Projects": False,
        "Experience": False,
        "Certifications": False,
        "Achievements": False
    }

    text = resume_text.lower()

    section_keywords = {

        "Summary": [
            "summary",
            "profile",
            "objective"
        ],

        "Technical Skills": [
            "technical skills",
            "skills",
            "technical skill"
        ],

        "Education": [
            "education",
            "academic background"
        ],

        "Projects": [
            "projects",
            "project"
        ],

        "Experience": [
            "experience",
            "work experience"
        ],

        "Certifications": [
            "certifications",
            "certificates",
            "certification"
        ],

        "Achievements": [
            "achievements",
            "awards"
        ]
    }

    for section, keywords in section_keywords.items():

        for keyword in keywords:

            if keyword in text:

                sections[section] = True

                break

    return sections


# =========================================================
# COMMON SKILLS DATABASE
# =========================================================

def get_skills_database():

    skills_database = {

        # -------------------------------------------------
        # Programming Languages
        # -------------------------------------------------

        "Programming Languages": [

            "Python",
            "C++",
            "Java",
            "JavaScript",
            "C",
            "C#",
            "PHP",
            "Ruby",
            "Go"

        ],


        # -------------------------------------------------
        # Core Computer Science
        # -------------------------------------------------

        "Core Computer Science": [

            "Data Structures",
            "Algorithms",
            "Data Structures and Algorithms",

            "OOP",
            "Object Oriented Programming",

            "DBMS",

            "Operating Systems",
            "Operating System",

            "Computer Networks",
            "Computer Network"

        ],


        # -------------------------------------------------
        # Data Science & AI
        # -------------------------------------------------

        "Data Science & AI": [

            "Pandas",
            "NumPy",
            "Matplotlib",
            "Seaborn",

            "Scikit-learn",

            "TensorFlow",
            "PyTorch",

            "Machine Learning",
            "Deep Learning",
            "Artificial Intelligence",

            "Data Analysis",
            "Data Visualization",

            "Natural Language Processing",
            "NLP"

        ],


        # -------------------------------------------------
        # Web Development
        # -------------------------------------------------

        "Web Development": [

            "HTML",
            "CSS",
            "JavaScript",

            "React",
            "Node.js",
            "Express.js",

            "Django",
            "Flask",

            "REST API",

            "Bootstrap"

        ],


        # -------------------------------------------------
        # Databases
        # -------------------------------------------------

        "Databases": [

            "SQL",
            "MySQL",
            "MongoDB",
            "PostgreSQL",

            "SQLite",
            "Oracle"

        ],


        # -------------------------------------------------
        # Tools & Technologies
        # -------------------------------------------------

        "Tools & Technologies": [

            "Git",
            "GitHub",

            "VS Code",

            "Docker",
            "Postman",

            "Streamlit",
            "Jupyter"

        ],


        # -------------------------------------------------
        # Cloud & DevOps
        # -------------------------------------------------

        "Cloud & DevOps": [

            "AWS",
            "Microsoft Azure",
            "Google Cloud",

            "Linux",

            "CI/CD",

            "Kubernetes"

        ]
    }

    return skills_database


# =========================================================
# RESUME SKILL EXTRACTION
# =========================================================

def extract_skills(resume_text):

    skills_database = get_skills_database()

    text = resume_text.lower()

    detected_skills = {}

    for category, skills in skills_database.items():

        detected_skills[category] = []

        for skill in skills:

            if skill_exists(text, skill):

                detected_skills[category].append(
                    skill
                )

    return detected_skills


# =========================================================
# RESUME COMPLETENESS
# =========================================================

def calculate_completeness(sections):

    total_sections = len(sections)

    completed_sections = 0

    for found in sections.values():

        if found:

            completed_sections += 1

    if total_sections == 0:

        return 0

    completeness = (
        completed_sections /
        total_sections
    ) * 100

    return round(
        completeness,
        2
    )


# =========================================================
# JOB DESCRIPTION SKILL EXTRACTION
# =========================================================

def extract_job_skills(job_description):

    skills_database = get_skills_database()

    text = job_description.lower()

    detected_skills = {}

    for category, skills in skills_database.items():

        detected_skills[category] = []

        for skill in skills:

            if skill_exists(text, skill):

                detected_skills[category].append(
                    skill
                )

    return detected_skills


# =========================================================
# SKILL NORMALIZATION
# =========================================================

def normalize_skill(skill):

    skill = skill.lower().strip()

    skill_aliases = {

        # -------------------------------------------------
        # Programming
        # -------------------------------------------------

        "py":
            "python",

        "cpp":
            "c++",

        "c plus plus":
            "c++",


        # -------------------------------------------------
        # DSA
        # -------------------------------------------------

        "dsa":
            "data structures and algorithms",

        "data structures & algorithms":
            "data structures and algorithms",

        "data structures algorithms":
            "data structures and algorithms",

        "data structures and algorithms":
            "data structures and algorithms",

        "algorithms":
            "algorithms",

        "data structures":
            "data structures",


        # -------------------------------------------------
        # OOP
        # -------------------------------------------------

        "oop":
            "object oriented programming",

        "object-oriented programming":
            "object oriented programming",

        "object oriented programming":
            "object oriented programming",


        # -------------------------------------------------
        # DBMS
        # -------------------------------------------------

        "database management system":
            "dbms",

        "database management systems":
            "dbms",

        "dbms":
            "dbms",


        # -------------------------------------------------
        # Operating Systems
        # -------------------------------------------------

        "os":
            "operating systems",

        "operating system":
            "operating systems",

        "operating systems":
            "operating systems",


        # -------------------------------------------------
        # Computer Networks
        # -------------------------------------------------

        "computer network":
            "computer networks",

        "computer networks":
            "computer networks",


        # -------------------------------------------------
        # Machine Learning
        # -------------------------------------------------

        "ml":
            "machine learning",

        "machine learning":
            "machine learning",


        # -------------------------------------------------
        # Artificial Intelligence
        # -------------------------------------------------

        "ai":
            "artificial intelligence",

        "artificial intelligence":
            "artificial intelligence",


        # -------------------------------------------------
        # NLP
        # -------------------------------------------------

        "nlp":
            "natural language processing",

        "natural language processing":
            "natural language processing",


        # -------------------------------------------------
        # REST API
        # -------------------------------------------------

        "restful api":
            "rest api",

        "restful apis":
            "rest api",

        "rest api":
            "rest api",


        # -------------------------------------------------
        # Databases
        # -------------------------------------------------

        "mysql database":
            "mysql",

        "sql database":
            "sql",

        "mysql":
            "mysql",

        "sql":
            "sql",


        # -------------------------------------------------
        # Version Control
        # -------------------------------------------------

        "github":
            "github",

        "git":
            "git"
    }

    return skill_aliases.get(
        skill,
        skill
    )


# =========================================================
# RESUME VS JOB SKILL MATCHING
# =========================================================

def match_skills(
    resume_skills,
    job_skills
):

    # -------------------------------------------------
    # Convert Resume Skills to List
    # -------------------------------------------------

    resume_skill_list = []

    for category, skills in resume_skills.items():

        for skill in skills:

            normalized_skill = normalize_skill(
                skill
            )

            resume_skill_list.append(
                normalized_skill
            )


    # -------------------------------------------------
    # Convert Job Skills to List
    # -------------------------------------------------

    job_skill_list = []

    for category, skills in job_skills.items():

        for skill in skills:

            normalized_skill = normalize_skill(
                skill
            )

            job_skill_list.append(
                normalized_skill
            )


    # -------------------------------------------------
    # Remove Duplicate Skills
    # -------------------------------------------------

    resume_skill_list = list(
        dict.fromkeys(
            resume_skill_list
        )
    )

    job_skill_list = list(
        dict.fromkeys(
            job_skill_list
        )
    )


    # -------------------------------------------------
    # Find Matched Skills
    # -------------------------------------------------

    matched_skills = []

    for skill in job_skill_list:

        if skill in resume_skill_list:

            matched_skills.append(
                skill
            )


    # -------------------------------------------------
    # Find Missing Skills
    # -------------------------------------------------

    missing_skills = []

    for skill in job_skill_list:

        if skill not in resume_skill_list:

            missing_skills.append(
                skill
            )


    return (
        matched_skills,
        missing_skills
    )


# =========================================================
# JOB MATCH PERCENTAGE
# =========================================================

def calculate_job_match(
    matched_skills,
    job_skills
):

    # -------------------------------------------------
    # Normalize Job Skills
    # -------------------------------------------------

    normalized_job_skills = []

    for category, skills in job_skills.items():

        for skill in skills:

            normalized_skill = normalize_skill(
                skill
            )

            normalized_job_skills.append(
                normalized_skill
            )


    # -------------------------------------------------
    # Remove Duplicate Skills
    # -------------------------------------------------

    normalized_job_skills = list(
        dict.fromkeys(
            normalized_job_skills
        )
    )


    # -------------------------------------------------
    # Calculate Total Job Skills
    # -------------------------------------------------

    total_job_skills = len(
        normalized_job_skills
    )


    if total_job_skills == 0:

        return 0


    # -------------------------------------------------
    # Calculate Match Percentage
    # -------------------------------------------------

    match_percentage = (

        len(matched_skills)
        /
        total_job_skills

    ) * 100


    return round(
        match_percentage,
        2
    )


# =========================================================
# NLP - TF-IDF + COSINE SIMILARITY
# =========================================================

def calculate_text_similarity(
    resume_text,
    job_description
):

    # -------------------------------------------------
    # Check Empty Text
    # -------------------------------------------------

    if (
        not resume_text.strip()
        or
        not job_description.strip()
    ):

        return 0


    # -------------------------------------------------
    # Documents
    # -------------------------------------------------

    documents = [

        resume_text,
        job_description

    ]


    # -------------------------------------------------
    # TF-IDF Vectorizer
    # -------------------------------------------------

    vectorizer = TfidfVectorizer(

        stop_words="english"

    )


    # -------------------------------------------------
    # Convert Text to TF-IDF
    # -------------------------------------------------

    tfidf_matrix = vectorizer.fit_transform(
        documents
    )


    # -------------------------------------------------
    # Cosine Similarity
    # -------------------------------------------------

    similarity = cosine_similarity(

        tfidf_matrix[0:1],
        tfidf_matrix[1:2]

    )


    # -------------------------------------------------
    # Convert Similarity to Percentage
    # -------------------------------------------------

    similarity_percentage = (

        similarity[0][0] * 100

    )


    return round(
        similarity_percentage,
        2
    )

# =========================================================
# RESUME SCORE
# =========================================================

def calculate_resume_score(
    sections,
    skills,
    resume_text
):
    """
    Calculate an overall resume score out of 100.

    Scoring:
    - Resume Sections: 30 points
    - Technical Skills: 25 points
    - Resume Content: 20 points
    - Contact Information: 15 points
    - Resume Length: 10 points
    """

    score = 0

    # -----------------------------------------------------
    # 1. SECTION SCORE - 30 POINTS
    # -----------------------------------------------------

    total_sections = len(sections)

    completed_sections = sum(
        1 for found in sections.values()
        if found
    )

    if total_sections > 0:

        section_score = (
            completed_sections /
            total_sections
        ) * 30

        score += section_score


    # -----------------------------------------------------
    # 2. TECHNICAL SKILLS SCORE - 25 POINTS
    # -----------------------------------------------------

    total_skills = 0

    for category, skill_list in skills.items():

        total_skills += len(skill_list)


    if total_skills >= 10:

        skill_score = 25

    elif total_skills >= 7:

        skill_score = 20

    elif total_skills >= 5:

        skill_score = 15

    elif total_skills >= 3:

        skill_score = 10

    elif total_skills >= 1:

        skill_score = 5

    else:

        skill_score = 0


    score += skill_score


    # -----------------------------------------------------
    # 3. CONTENT SCORE - 20 POINTS
    # -----------------------------------------------------

    word_count = len(
        resume_text.split()
    )

    if word_count >= 400:

        content_score = 20

    elif word_count >= 300:

        content_score = 17

    elif word_count >= 200:

        content_score = 14

    elif word_count >= 100:

        content_score = 8

    else:

        content_score = 3


    score += content_score


    # -----------------------------------------------------
    # 4. CONTACT INFORMATION - 15 POINTS
    # -----------------------------------------------------

    text = resume_text.lower()

    contact_score = 0


    # Email
    email_pattern = (
        r"[a-zA-Z0-9._%+-]+@"
        r"[a-zA-Z0-9.-]+\."
        r"[a-zA-Z]{2,}"
    )

    if re.search(
        email_pattern,
        resume_text
    ):

        contact_score += 5


    # Phone number
    phone_pattern = (
        r"(\+91[\s-]?)?"
        r"[6-9]\d{9}"
    )

    if re.search(
        phone_pattern,
        resume_text
    ):

        contact_score += 5


    # LinkedIn / GitHub
    if (
        "linkedin.com" in text
        or
        "github.com" in text
    ):

        contact_score += 5


    score += contact_score


    # -----------------------------------------------------
    # 5. RESUME LENGTH - 10 POINTS
    # -----------------------------------------------------

    if 300 <= word_count <= 1000:

        length_score = 10

    elif 200 <= word_count < 300:

        length_score = 7

    elif 100 <= word_count < 200:

        length_score = 5

    else:

        length_score = 3


    score += length_score


    return min(
        round(score),
        100
    )


# =========================================================
# ATS SCORE
# =========================================================

def calculate_ats_score(
    sections,
    skills,
    resume_text
):
    """
    Calculate ATS compatibility score out of 100.

    Checks:
    - Standard resume sections
    - Technical skills
    - Contact information
    - Resume content
    - ATS-friendly keywords
    """

    score = 0

    text = resume_text.lower()


    # -----------------------------------------------------
    # 1. STANDARD SECTIONS - 30 POINTS
    # -----------------------------------------------------

    important_sections = [
        "Summary",
        "Technical Skills",
        "Education",
        "Projects",
        "Experience",
        "Certifications"
    ]

    found_sections = 0

    for section in important_sections:

        if sections.get(
            section,
            False
        ):

            found_sections += 1


    section_score = (
        found_sections /
        len(important_sections)
    ) * 30

    score += section_score


    # -----------------------------------------------------
    # 2. TECHNICAL SKILLS - 25 POINTS
    # -----------------------------------------------------

    total_skills = 0

    for category, skill_list in skills.items():

        total_skills += len(skill_list)


    if total_skills >= 10:

        skill_score = 25

    elif total_skills >= 7:

        skill_score = 20

    elif total_skills >= 5:

        skill_score = 15

    elif total_skills >= 3:

        skill_score = 10

    elif total_skills >= 1:

        skill_score = 5

    else:

        skill_score = 0


    score += skill_score


    # -----------------------------------------------------
    # 3. CONTACT INFORMATION - 20 POINTS
    # -----------------------------------------------------

    contact_score = 0


    # Email
    email_pattern = (
        r"[a-zA-Z0-9._%+-]+@"
        r"[a-zA-Z0-9.-]+\."
        r"[a-zA-Z]{2,}"
    )

    if re.search(
        email_pattern,
        resume_text
    ):

        contact_score += 7


    # Phone
    phone_pattern = (
        r"(\+91[\s-]?)?"
        r"[6-9]\d{9}"
    )

    if re.search(
        phone_pattern,
        resume_text
    ):

        contact_score += 7


    # LinkedIn / GitHub
    if (
        "linkedin.com" in text
        or
        "github.com" in text
    ):

        contact_score += 6


    score += contact_score


    # -----------------------------------------------------
    # 4. KEYWORD / CONTENT QUALITY - 15 POINTS
    # -----------------------------------------------------

    ats_keywords = [
        "developed",
        "designed",
        "implemented",
        "created",
        "managed",
        "analyzed",
        "built",
        "project",
        "experience",
        "skills",
        "education"
    ]


    detected_keywords = 0

    for keyword in ats_keywords:

        if keyword in text:

            detected_keywords += 1


    keyword_score = (
        detected_keywords /
        len(ats_keywords)
    ) * 15

    score += keyword_score


    # -----------------------------------------------------
    # 5. CONTENT LENGTH - 10 POINTS
    # -----------------------------------------------------

    word_count = len(
        resume_text.split()
    )


    if 300 <= word_count <= 1000:

        length_score = 10

    elif 200 <= word_count < 300:

        length_score = 7

    elif word_count > 1000:

        length_score = 5

    else:

        length_score = 3


    score += length_score


    return min(
        round(score),
        100
    )

# =========================================================
# ATS DETAILED ANALYSIS
# =========================================================

def ats_detailed_analysis(sections, skills, resume_text):

    text = resume_text.lower()

    analysis = {
        "contact": {},
        "sections": {},
        "keywords": {},
        "length": {}
    }

    # -----------------------------------------------------
    # 1. CONTACT INFORMATION
    # -----------------------------------------------------

    # Email
    email_pattern = (
        r"[a-zA-Z0-9._%+-]+@"
        r"[a-zA-Z0-9.-]+\."
        r"[a-zA-Z]{2,}"
    )

    email_found = re.search(
        email_pattern,
        resume_text
    ) is not None

    analysis["contact"]["Email"] = email_found


    # Phone
    phone_pattern = (
        r"(\+91[\s-]?)?"
        r"[6-9]\d{9}"
    )

    phone_found = re.search(
        phone_pattern,
        resume_text
    ) is not None

    analysis["contact"]["Phone"] = phone_found


    # LinkedIn
    linkedin_found = (
        "linkedin.com" in text
        or
        "linkedin" in text
    )

    analysis["contact"]["LinkedIn"] = linkedin_found


    # GitHub
    github_found = (
        "github.com" in text
        or
        "github" in text
    )

    analysis["contact"]["GitHub"] = github_found


    # -----------------------------------------------------
    # 2. RESUME SECTIONS
    # -----------------------------------------------------

    important_sections = [
        "Summary",
        "Technical Skills",
        "Education",
        "Projects",
        "Experience",
        "Certifications",
        "Achievements"
    ]

    for section in important_sections:

        analysis["sections"][section] = (
            sections.get(
                section,
                False
            )
        )


    # -----------------------------------------------------
    # 3. ATS KEYWORDS
    # -----------------------------------------------------

    ats_keywords = [
        "developed",
        "designed",
        "implemented",
        "created",
        "built",
        "managed",
        "analyzed",
        "tested",
        "optimized",
        "deployed",
        "integrated"
    ]

    detected_keywords = []
    missing_keywords = []

    for keyword in ats_keywords:

        if keyword in text:

            detected_keywords.append(
                keyword
            )

        else:

            missing_keywords.append(
                keyword
            )


    analysis["keywords"] = {
        "detected": list(
            dict.fromkeys(
                detected_keywords
            )
        ),
        "missing": list(
            dict.fromkeys(
                missing_keywords
            )
        )
    }


    # -----------------------------------------------------
    # 4. RESUME LENGTH
    # -----------------------------------------------------

    word_count = len(
        resume_text.split()
    )

    analysis["length"] = {
        "word_count": word_count
    }


    if word_count < 200:

        analysis["length"]["status"] = (
            "Too Short"
        )

    elif word_count <= 1000:

        analysis["length"]["status"] = (
            "Good"
        )

    else:

        analysis["length"]["status"] = (
            "Too Long"
        )


    return analysis


# =========================================================
# RESUME IMPROVEMENT SUGGESTIONS
# =========================================================

def generate_improvement_suggestions(
    sections,
    skills,
    resume_text
):

    suggestions = []

    text = resume_text.lower()


    # -----------------------------------------------------
    # 1. SECTION SUGGESTIONS
    # -----------------------------------------------------

    if not sections.get(
        "Summary",
        False
    ):

        suggestions.append(
            "Add a professional Summary or Objective "
            "section at the beginning of your resume."
        )


    if not sections.get(
        "Technical Skills",
        False
    ):

        suggestions.append(
            "Add a dedicated Technical Skills section "
            "with relevant programming languages, tools "
            "and technologies."
        )


    if not sections.get(
        "Education",
        False
    ):

        suggestions.append(
            "Add an Education section containing your "
            "degree, university and relevant academic details."
        )


    if not sections.get(
        "Projects",
        False
    ):

        suggestions.append(
            "Add a Projects section and describe your "
            "important academic or personal projects."
        )


    if not sections.get(
        "Experience",
        False
    ):

        suggestions.append(
            "No Experience section was detected. If you "
            "have internship, training or work experience, "
            "consider adding it."
        )


    if not sections.get(
        "Certifications",
        False
    ):

        suggestions.append(
            "Consider adding relevant certifications, "
            "courses or training programs."
        )


    if not sections.get(
        "Achievements",
        False
    ):

        suggestions.append(
            "Consider adding an Achievements section for "
            "awards, competitions, academic achievements "
            "or other accomplishments."
        )


    # -----------------------------------------------------
    # 2. CONTACT INFORMATION
    # -----------------------------------------------------

    email_pattern = (
        r"[a-zA-Z0-9._%+-]+@"
        r"[a-zA-Z0-9.-]+\."
        r"[a-zA-Z]{2,}"
    )

    if not re.search(
        email_pattern,
        resume_text
    ):

        suggestions.append(
            "Add a professional email address to your resume."
        )


    phone_pattern = (
        r"(\+91[\s-]?)?"
        r"[6-9]\d{9}"
    )

    if not re.search(
        phone_pattern,
        resume_text
    ):

        suggestions.append(
            "Add a valid phone number so recruiters can "
            "easily contact you."
        )


    if (
        "linkedin.com" not in text
        and
        "linkedin" not in text
    ):

        suggestions.append(
            "Consider adding your LinkedIn profile URL."
        )


    if (
        "github.com" not in text
        and
        "github" not in text
    ):

        suggestions.append(
            "Consider adding your GitHub profile if you "
            "have relevant technical projects."
        )


    # -----------------------------------------------------
    # 3. SKILL SUGGESTIONS
    # -----------------------------------------------------

    total_skills = 0

    for category, skill_list in skills.items():

        total_skills += len(skill_list)


    if total_skills == 0:

        suggestions.append(
            "No technical skills were detected. Add a "
            "Technical Skills section containing your "
            "relevant skills."
        )

    elif total_skills < 5:

        suggestions.append(
            "Only a few technical skills were detected. "
            "Consider adding more relevant skills that "
            "you genuinely know."
        )


    # -----------------------------------------------------
    # 4. KEYWORD / ACTION VERB SUGGESTIONS
    # -----------------------------------------------------

    action_verbs = [
        "developed",
        "designed",
        "implemented",
        "created",
        "built",
        "analyzed",
        "tested",
        "optimized",
        "deployed"
    ]

    detected_action_verbs = 0

    for verb in action_verbs:

        if verb in text:

            detected_action_verbs += 1


    if detected_action_verbs < 2:

        suggestions.append(
            "Use stronger action verbs such as Developed, "
            "Designed, Implemented, Built, Analyzed and "
            "Optimized when describing your work and projects."
        )


    # -----------------------------------------------------
    # 5. CONTENT LENGTH
    # -----------------------------------------------------

    word_count = len(
        resume_text.split()
    )


    if word_count < 200:

        suggestions.append(
            "Your resume appears very short. Add relevant "
            "project details, technical skills, achievements "
            "or experience where applicable."
        )


    elif word_count > 1000:

        suggestions.append(
            "Your resume appears lengthy. Consider removing "
            "repetitive or less relevant information."
        )


    # -----------------------------------------------------
    # 6. DEFAULT MESSAGE
    # -----------------------------------------------------

    if not suggestions:

        suggestions.append(
            "Your resume has a good basic structure. "
            "Continue tailoring it to each job description "
            "and keep your content concise and relevant."
        )


    return suggestions

# =========================================================
# JOB KEYWORD EXTRACTION
# =========================================================

def extract_job_keywords(job_description):

    text = job_description.lower()

    keywords = [
        "python",
        "java",
        "c",
        "c++",
        "javascript",
        "html",
        "css",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "scikit-learn",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "data science",
        "data analysis",
        "django",
        "flask",
        "fastapi",
        "react",
        "node.js",
        "express",
        "rest api",
        "git",
        "github",
        "docker",
        "aws",
        "azure",
        "power bi",
        "tableau",
        "excel",
        "tensorflow",
        "pytorch"
    ]

    detected_keywords = []

    for keyword in keywords:

        if keyword in text:

            detected_keywords.append(
                keyword
            )

    return list(
        dict.fromkeys(
            detected_keywords
        )
    )


# =========================================================
# MATCH JOB KEYWORDS WITH RESUME
# =========================================================

def match_job_keywords(
    resume_text,
    job_keywords
):

    resume_text_lower = resume_text.lower()

    matched_keywords = []
    missing_keywords = []

    for keyword in job_keywords:

        if keyword in resume_text_lower:

            matched_keywords.append(
                keyword
            )

        else:

            missing_keywords.append(
                keyword
            )

    return (
        matched_keywords,
        missing_keywords
    )


# =========================================================
# CALCULATE KEYWORD MATCH
# =========================================================

def calculate_keyword_match(
    matched_keywords,
    job_keywords
):

    if not job_keywords:

        return 0

    score = (
        len(matched_keywords)
        /
        len(job_keywords)
    ) * 100

    return round(score)


# =========================================================
# FINAL JOB MATCH SCORE
# =========================================================

def calculate_final_job_match(
    skill_match,
    keyword_match,
    text_similarity
):

    final_score = (
        (skill_match * 0.50)
        +
        (keyword_match * 0.25)
        +
        (text_similarity * 0.25)
    )

    return round(
        final_score
    )


# =========================================================
# JOB-SPECIFIC RECOMMENDATIONS
# =========================================================

def generate_job_recommendations(
    matched_skills,
    missing_skills,
    matched_keywords,
    missing_keywords
):

    recommendations = []


    # -----------------------------------------------------
    # Missing Skills
    # -----------------------------------------------------

    if missing_skills:

        skills_text = ", ".join(
            skill.title()
            for skill in missing_skills[:5]
        )

        recommendations.append(
            f"The job requires skills that were not "
            f"detected in your resume: {skills_text}. "
            f"Add them only if you genuinely have "
            f"experience with these technologies."
        )


    # -----------------------------------------------------
    # Missing Keywords
    # -----------------------------------------------------

    if missing_keywords:

        keywords_text = ", ".join(
            keyword.title()
            for keyword in missing_keywords[:5]
        )

        recommendations.append(
            f"Consider reviewing these job-specific "
            f"keywords: {keywords_text}. If they are "
            f"relevant to your actual experience, include "
            f"them naturally in your resume."
        )


    # -----------------------------------------------------
    # Matched Skills
    # -----------------------------------------------------

    if len(matched_skills) >= 5:

        recommendations.append(
            "Good technical skill alignment with "
            "the job description."
        )


    elif len(matched_skills) > 0:

        recommendations.append(
            "You have some relevant technical skills. "
            "Consider strengthening the connection between "
            "your projects and the job requirements."
        )


    else:

        recommendations.append(
            "Very few matching technical skills were "
            "detected. Carefully compare your actual "
            "skills with the job requirements."
        )


    # -----------------------------------------------------
    # Matched Keywords
    # -----------------------------------------------------

    if len(matched_keywords) >= 5:

        recommendations.append(
            "Your resume contains several important "
            "keywords from the job description."
        )


    # -----------------------------------------------------
    # Default
    # -----------------------------------------------------

    if not recommendations:

        recommendations.append(
            "Your resume has been analyzed against "
            "the job description."
        )


    return recommendations

# =========================================================
# JOB ROLE RECOMMENDATION
# =========================================================

JOB_ROLE_SKILLS = {

    "Python Developer": [
        "python",
        "sql",
        "git",
        "github",
        "django",
        "flask",
        "fastapi",
        "rest api"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "excel",
        "power bi",
        "tableau"
    ],

    "Data Scientist": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "machine learning",
        "scikit-learn",
        "statistics"
    ],

    "Backend Developer": [
        "python",
        "java",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "django",
        "flask",
        "fastapi",
        "rest api",
        "git"
    ],

    "ML Engineer": [
        "python",
        "numpy",
        "pandas",
        "scikit-learn",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "sql"
    ]
}


# =========================================================
# CALCULATE JOB ROLE MATCH
# =========================================================

def calculate_role_match(
    resume_skills,
    required_skills
):

    # Convert all resume skills into one set
    resume_skill_set = set()

    for category, skill_list in resume_skills.items():

        for skill in skill_list:

            resume_skill_set.add(
                skill.lower()
            )


    # Find matching skills
    matched_skills = []

    for skill in required_skills:

        if skill.lower() in resume_skill_set:

            matched_skills.append(
                skill
            )


    # Calculate percentage
    if not required_skills:

        score = 0

    else:

        score = (
            len(matched_skills)
            /
            len(required_skills)
        ) * 100


    return round(score)


# =========================================================
# RECOMMEND JOB ROLES
# =========================================================

def recommend_job_roles(
    resume_skills
):

    role_results = []


    for role, required_skills in JOB_ROLE_SKILLS.items():

        score = calculate_role_match(
            resume_skills,
            required_skills
        )

        role_results.append({
            "role": role,
            "score": score
        })


    # Sort highest score first
    role_results.sort(
        key=lambda x: x["score"],
        reverse=True
    )


    return role_results

