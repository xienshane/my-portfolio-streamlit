import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="My Portfolio | Lovely Shane P. Ong",
    page_icon="assets/avatartion.png", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with modern design and Google Fonts
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
    /* Global Styles */
    .main {
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Playfair Display', serif;
    }
    
    /* Main header */
    .main-header {
        font-size: 4rem;
        color: #d4c2f1;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #7E57C2, #E91E63);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Section headers */
    .section-header {
        font-size: 2.5rem;
        color: #dccdfb;
        border-bottom: 3px solid;
        border-image: linear-gradient(90deg, #7E57C2, #E91E63) 1;
        padding-bottom: 0.8rem;
        margin-top: 3rem;
        margin-bottom: 2rem;
        font-weight: 600;
    }
    
    /* Gradient background for hero section */
    .hero-section {
        background: linear-gradient(135deg, #5530a1 0%, #e8f4f8 100%);
        padding: 3rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(126, 87, 194, 0.1);
    }
    
    /* Enhanced project cards */
    .project-card {
        background: linear-gradient(145deg, #6744c5 0%, #f8f5ff 100%);
        padding: 2rem;
        border-radius: 16px;
        margin: 1.5rem 0;
        border-left: 6px solid #7E57C2;
        box-shadow: 0 8px 25px rgba(126, 87, 194, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .project-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(126, 87, 194, 0.2);
    }
    
    /* Skill bars with gradient */
    .skill-container {
        background: #482d88;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid #e9e1ff;
    }
    
    .skill-bar-container {
        background-color: #582cbe;
        border-radius: 10px;
        margin: 0.8rem 0;
        height: 12px;
        overflow: hidden;
    }
    
    .skill-fill {
        background: linear-gradient(90deg, #7E57C2, #E91E63);
        height: 100%;
        border-radius: 10px;
        transition: width 1s ease-in-out;
    }
    
    /* Navigation styling */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #5826cd 0%, #ffffff 100%);
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, #7E57C2, #E91E63);
        color: rgb(246, 243, 247);
        border: none;
        padding: 0.7rem 1.5rem;
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(126, 87, 194, 0.4);
    }
    
    /* Metric cards */
    .metric-card {
        background: rgb(154, 50, 185);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 5px 15px rgba(0,0,0,0.08);
        border: 1px solid #f0f0f0;
        color: #594974;
    }
    
    /* Contact form styling */
    .contact-form {
        background: linear-gradient(145deg, #712995 0%, #c4acfa 100%);
        padding: 2rem;
        border-radius: 16px;
        box-shadow: 0 8px 25px rgba(126, 87, 194, 0.1);
    }
    
    /* Profile image styling */
    .profile-image {
        border-radius: 20px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.1);
        border: 5px solid rgb(218, 171, 228);
    }
    
    /* Badge styling */
    .tech-badge {
        background: linear-gradient(135deg, #7E57C2, #E91E63);
        color: rgb(241, 223, 255);
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.2rem;
        display: inline-block;
        font-weight: 500;
    }
    
    /* Footer styling */
    .footer {
        background: linear-gradient(135deg, #4b3381 0%, #e2a2f8 100%);
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        margin-top: 3rem;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #563b95;
        border-radius: 8px 8px 0px 0px;
        gap: 1rem;
        padding: 1rem;
        font-weight: 500;
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #7E57C2, #E91E63);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation with enhanced styling
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 1rem;'>
        <h2 style='color: #7E57C2; margin-bottom: 2rem;'>Portfolio Navigation</h2>
    </div>
    """, unsafe_allow_html=True)
    
    section = st.radio(
        "Explore My Journey:",
        ["Home", "About Me", "Portfolio", "Skills", "Analytics", "Contact"],
        key="nav"
    )
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.9rem;'>
        <p>Built with 💜 using Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

# Header Section - FIXED
if section == "Home":
    st.markdown('<div class="main-header">Lovely Shane P. Ong</div>', unsafe_allow_html=True)
    
    # Hero Section
    st.markdown('<div class="hero-section">', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Profile picture with enhanced styling - FIXED DEPRECATION WARNING
        st.image("assets/lovely.jpg", 
                width=300, caption="Lovely Shane P. Ong", use_container_width=True,  # CHANGED HERE
                output_format="auto")
    
    with col2:
        st.markdown("""
        <div style='padding: 1rem;'>
            <h1 style='color: #5E35B1; margin-bottom: 1rem;'>Hi, I'm Lovely Shane 👋</h1>
            <h3 style='color: #ffffff; margin-bottom: 1.5rem;'>BS Computer Science Student</h3>
            <p style='font-size: 1.1rem; line-height: 1.6; color: #ffffff;'>
            Passionate about technology, coding, and creating innovative solutions. 
            I'm continuously learning and exploring new skills in software development, 
            data analysis, and UI/UX design. Currently in my 3rd year, I'm excited to 
            transform ideas into impactful digital experiences.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced metrics
        st.markdown("<br>", unsafe_allow_html=True)
        stats_col1, stats_col2, stats_col3 = st.columns(3)
        with stats_col1:
            st.markdown("""
            <div class='metric-card'>
                <h3 style='color: #ffffff; margin: 0;'>4+</h3>
                <p style='color: #ffffff; margin: 0;'>Projects</p>
            </div>
            """, unsafe_allow_html=True)
        with stats_col2:
            st.markdown("""
            <div class='metric-card'>
                <h3 style='color: #ffffff; margin: 0;'>3rd</h3>
                <p style='color: #ffffff; margin: 0;'>Year</p>
            </div>
            """, unsafe_allow_html=True)
        with stats_col3:
            st.markdown("""
            <div class='metric-card'>
                <h3 style='color: #ffffff; margin: 0;'>3+</h3>
                <p style='color: #ffffff; margin: 0;'>Passion Projects</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# About Me Section - FIXED
elif section == "About Me":
    st.markdown('<div class="section-header">About Me</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🎯 Biography", "🎓 Education", "🌟 Experience & Projects"])
    
    with tab1:
        col1, col2 = st.columns([2, 1])
        with col1:
            # Using Streamlit components instead of HTML
            st.subheader("My Journey in Computer Science")
            st.write("""
            As a dedicated 3rd-year BS Computer Science student, I've immersed myself in 
            various aspects of technology—from web and mobile development to game design 
            and software engineering. My journey began with curiosity and has evolved into 
            a passion for creating digital solutions that make a difference.
            """)
            
            st.subheader("My Development Philosophy")
            st.write("""
            • **Continuous Learning:** Embracing emerging technologies and methodologies  
            • **Clean Code:** Writing maintainable, efficient, and scalable solutions  
            • **Collaborative Spirit:** Thriving in team environments and knowledge sharing  
            • **Real-World Impact:** Solving practical challenges with creative approaches
            """)
        
        with col2:
            # Quick Facts using Streamlit components
            with st.container():
                st.subheader("Quick Facts")
                st.write("🎓 3rd Year Student")
                st.write("💻 Full-Stack Enthusiast")
                st.write("📱 Mobile Developer")
                st.write("🎮 Game Developer")
                st.write("🌟 Hackathon Participant")
    
    with tab2:
        # Education section using Streamlit components
        st.subheader("Educational Journey")
        
        # Enhanced education timeline
        edu_data = {
            'Degree': ['BS Computer Science'],
            'Institution': ['Cebu Institute of Technology University'],
            'Year': ['3rd Year (2022-Present)'],
            'Focus Areas': ['Software Engineering, Web & Mobile Development, Game Design'],
            'GPA': ['4.3/5.0']
        }
        edu_df = pd.DataFrame(edu_data)
        
        # Styled dataframe
        st.dataframe(
            edu_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Degree": st.column_config.TextColumn("Degree", width="medium"),
                "Institution": st.column_config.TextColumn("Institution", width="large"),
                "Year": st.column_config.TextColumn("Timeline", width="medium"),
                "Focus Areas": st.column_config.TextColumn("Specialization", width="large"),
                "GPA": st.column_config.TextColumn("Performance", width="small")
            }
        )
    
    with tab3:
        # Experience section using Streamlit components
        st.subheader("Projects & Development Experience")
        st.write("""
        Throughout my academic journey, I've worked on diverse projects that span multiple 
        domains of computer science. Each project represents a step forward in my technical 
        growth and problem-solving capabilities.
        """)
        
        exp_col1, exp_col2 = st.columns(2)
        
        with exp_col1:
            with st.expander("🚀 **Web Development Projects**", expanded=True):
                st.write("""
                - **Lovely Juice:** PHP-based e-commerce platform
                - **SuSTEM:** React-based educational gaming platform
                - **Various University Web Applications**
                """)
        
        with exp_col2:
            with st.expander("📱 **Mobile & Game Development**", expanded=True):
                st.write("""
                - **FlickView:** Kotlin/Java movie review app
                - **TypeWiz:** Java FXGL typing game
                - **Android Development Projects**
                """)
# Portfolio Section
elif section == "Portfolio":
    st.markdown('<div class="section-header">My Projects</div>', unsafe_allow_html=True)
    
    # Project filters
    col1, col2 = st.columns([2, 1])
    with col1:
        tech_filter = st.selectbox("Filter by Technology", ["All", "PHP", "Kotlin", "Java", "React", "TypeScript"])
    with col2:
        category_filter = st.selectbox("Filter by Category", ["All", "Web App", "Mobile App", "Game Development"])
    
    # Updated projects with enhanced descriptions
    projects = [
        {
            "title": "Lovely Juice - E-commerce Platform",
            "description": "A comprehensive PHP-based smoothie ordering web application featuring user authentication, product management, and order processing system.",
            "technologies": ["PHP", "HTML", "CSS", "JavaScript", "MySQL"],
            "category": "Web App",
            "year": 2025,
            "github": "https://github.com/xienshane/Lovely_Juice",
            "highlights": ["User Authentication", "Product Catalog", "Order Management", "Database Integration"]
        },
        {
            "title": "FlickView - Movie Review Platform",
            "description": "Feature-rich mobile application for movie enthusiasts to explore, review, and share opinions on films with seamless API integration.",
            "technologies": ["Kotlin", "Java", "Android Studio", "REST API"],
            "category": "Mobile App",
            "year": 2025,
            "github": "https://github.com/xienshane/FlickView",
            "highlights": ["REST API Integration", "Responsive UI", "Movie Database", "User Reviews"]
        },
        {
            "title": "TypeWiz - Educational Typing Game",
            "description": "An engaging Java FXGL-based typing game that combines entertainment with skill development through wizard-themed gameplay mechanics.",
            "technologies": ["Java", "FXGL", "Game Development"],
            "category": "Game Development",
            "year": 2025,
            "github": "https://github.com/xienshane/TypeWiz",
            "highlights": ["Object-Oriented Design", "Game Mechanics", "Interactive UI", "Performance Optimization"]
        },
        {
            "title": "SuSTEM - Educational Gaming Platform",
            "description": "A React-based multiplayer educational platform designed to revolutionize STEM learning through collaborative gaming experiences.",
            "technologies": ["TypeScript", "React", "Web Development"],
            "category": "Web App",
            "year": 2025,
            "github": "https://github.com/xienshane/SuSTEM",
            "highlights": ["Multiplayer Features", "STEM Education", "React Framework", "Deployed on Render"]
        }
    ]
    
    # Display filtered projects
    filtered_projects = [
        p for p in projects 
        if (tech_filter == "All" or tech_filter in p["technologies"]) and 
           (category_filter == "All" or category_filter == p["category"])
    ]
    
    for project in filtered_projects:
        with st.container():
            st.markdown(f'<div class="project-card">', unsafe_allow_html=True)
            
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"<h3 style='color: #5E35B1;'>{project['title']}</h3>", unsafe_allow_html=True)
                st.markdown(f"<p style='color: #555; line-height: 1.6;'>{project['description']}</p>", unsafe_allow_html=True)
                
                # Technology badges
                tech_badges = "".join([f"<span class='tech-badge'>{tech}</span>" for tech in project["technologies"]])
                st.markdown(f"<div style='margin: 1rem 0;'>{tech_badges}</div>", unsafe_allow_html=True)
                
                # Project highlights
                highlights_html = "".join([f"<li>{highlight}</li>" for highlight in project["highlights"]])
                st.markdown(f"<div style='margin-top: 1rem;'><strong>Key Features:</strong><ul>{highlights_html}</ul></div>", unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div style='text-align: center; padding: 1rem; background: #7E57C2; border-radius: 10px;'>
                    <p><strong>Year:</strong> {project['year']}</p>
                    <p><strong>Category:</strong> {project['category']}</p>
                    <br>
                    <a href='{project["github"]}' target='_blank' style='text-decoration: none;'>
                        <button style='background: linear-gradient(135deg, #7E57C2, #E91E63); color: white; border: none; padding: 0.5rem 1rem; border-radius: 6px; cursor: pointer;'>
                            View on GitHub
                        </button>
                    </a>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)

# Skills Section
elif section == "Skills":
    st.markdown('<div class="section-header">Technical Skills</div>', unsafe_allow_html=True)
    
    skills = {
        "Programming Languages": {
            "Python": 85, "Java": 75, "C++": 70, "Kotlin": 65, "TypeScript": 60
        },
        "Web Development": {
            "HTML/CSS": 80, "JavaScript": 75, "React": 70, "PHP": 75, "Streamlit": 85
        },
        "Tools & Platforms": {
            "Git": 80, "VS Code": 90, "Android Studio": 75, "MySQL": 70, "Jupyter": 85
        },
        "Software Development": {
            "OOP Principles": 85, "REST APIs": 75, "Game Development": 70, "Mobile Development": 70
        }
    }
    
    for category, skill_dict in skills.items():
        st.markdown(f"<h3 style='color: #fffff; margin-top: 2rem;'>{category}</h3>", unsafe_allow_html=True)
        
        for skill, proficiency in skill_dict.items():
            col1, col2, col3 = st.columns([2, 5, 1])
            with col1:
                st.markdown(f"<p style='font-weight: 500; color: #555;'>{skill}</p>", unsafe_allow_html=True)
            with col2:
                progress_html = f"""
                <div class='skill-bar-container'>
                    <div class='skill-fill' style='width: {proficiency}%;'></div>
                </div>
                """
                st.markdown(progress_html, unsafe_allow_html=True)
            with col3:
                st.markdown(f"<p style='font-weight: 600; color: #7E57C2;'>{proficiency}%</p>", unsafe_allow_html=True)
        
        st.markdown("---")

# Analytics Section
elif section == "Analytics":
    st.markdown('<div class="section-header">Learning Analytics</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Study hours chart
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        study_hours = [3, 4, 3, 5, 4, 2, 1]
        
        fig1 = px.bar(
            x=days, y=study_hours, 
            title="Weekly Study Hours Distribution",
            labels={'x': 'Day', 'y': 'Hours'},
            color=study_hours,
            color_continuous_scale='viridis'
        )
        fig1.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color="#555")
        )
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        # Skills progress
        skills = ['Python', 'Java', 'Web Dev', 'Mobile Dev', 'Game Dev']
        progress = [85, 75, 80, 70, 70]
        
        fig2 = px.line_polar(
            r=progress, theta=skills, 
            line_close=True,
            title="Skills Proficiency Radar",
            range_r=[0, 100]
        )
        fig2.update_traces(fill='toself')
        fig2.update_layout(
            polar=dict(
                bgcolor='rgba(0,0,0,0)',
                radialaxis=dict(visible=True, range=[0, 100])
            ),
            showlegend=False
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # Project timeline
    st.markdown("<h3 style='color: #5E35B1; margin-top: 2rem;'>Project Timeline</h3>", unsafe_allow_html=True)
    
    timeline_data = {
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        'Projects Started': [1, 2, 1, 3, 2, 1],
        'Projects Completed': [0, 1, 1, 2, 2, 1]
    }
    timeline_df = pd.DataFrame(timeline_data)
    
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(
        x=timeline_df['Month'], 
        y=timeline_df['Projects Started'], 
        mode='lines+markers', 
        name='Projects Started',
        line=dict(color='#7E57C2', width=3)
    ))
    fig3.add_trace(go.Scatter(
        x=timeline_df['Month'], 
        y=timeline_df['Projects Completed'], 
        mode='lines+markers', 
        name='Projects Completed',
        line=dict(color='#E91E63', width=3)
    ))
    fig3.update_layout(
        title='Project Progress Timeline',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#555")
    )
    st.plotly_chart(fig3, use_container_width=True)

# Contact Section
elif section == "Contact":
    st.markdown('<div class="section-header">Let\'s Connect</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="contact-form">', unsafe_allow_html=True)
        st.subheader("Send Me a Message")
        
        with st.form("contact_form", clear_on_submit=True):
            name = st.text_input("Your Name", placeholder="Enter your full name")
            email = st.text_input("Your Email", placeholder="Enter your email address")
            subject = st.selectbox("Subject", 
                                 ["Project Inquiry", "Collaboration Opportunity", "Job Opportunity", "Technical Discussion", "Other"])
            message = st.text_area("Your Message", height=150, placeholder="Tell me about your project or how we can work together...")
            
            submitted = st.form_submit_button("🚀 Send Message")
            if submitted:
                if name and email and message:
                    st.success("🎉 Thank you! Your message has been sent successfully. I'll get back to you within 24 hours.")
                    st.balloons()
                else:
                    st.error("⚠️ Please fill in all required fields.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        # Contact Information using Streamlit components instead of raw HTML
        contact_container = st.container()
        with contact_container:
            st.markdown("""
            <div style='padding: 2rem; background: linear-gradient(135deg, #1a1a2e, #16213e); 
                        border-radius: 16px; height: 100%; border: 1px solid #333344;'>
                <h3 style='color: #bb86fc;'>Get In Touch</h3>
            </div>
            """, unsafe_allow_html=True)
            
            # Contact details using Streamlit
            st.markdown("### 📧 Contact Information")
            st.write("**Email:** onglovelyshane71@gmail.com")
            st.write("**Phone:** +63 9912227739")
            st.write("**Location:** Philippines")
            
            st.markdown("---")
            
            # Social links using Streamlit buttons
            st.markdown("### 🔗 Connect With Me")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("GitHub", use_container_width=True):
                    st.markdown("[Visit GitHub](https://github.com/xienshane)")
            with col2:
                if st.button("LinkedIn", use_container_width=True):
                    st.markdown("[Visit LinkedIn](https://www.linkedin.com/in/lovely-shane-ong-9b23a327b/)")
            
            # Alternative: Direct links
            st.markdown("""
            **Quick Links:**
            - [GitHub Profile](https://github.com/xienshane)
            - [LinkedIn Profile](https://www.linkedin.com/in/lovely-shane-ong-9b23a327b/)
            """)
        
        # Download Resume
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style='text-align: center; padding: 1.5rem; background: #7E57C2; border-radius: 12px; box-shadow: 0 5px 15px rgba(0,0,0,0.08);'>
            <h4 style='color: #ffffff;'>Download My Resume</h4>
            <p style='color: #ffffff;'>Get a comprehensive overview of my skills and experience</p>
        </div>
        """, unsafe_allow_html=True)
        
        resume_path = "assets/LovelyShaneOng_Resume.pdf"
        try:
            with open(resume_path, "rb") as f:
                resume_bytes = f.read()
            
            st.download_button(
                label="📄 Download Resume (PDF)",
                data=resume_bytes,
                file_name="LovelyShaneOng_Resume.pdf",
                mime="application/pdf",
                use_container_width=True
            )
        except FileNotFoundError:
            st.warning("Resume file not found. Please check the file path.")

# Enhanced Footer
st.markdown("""
<div class='footer'>
    <h3 style='color: #ffffff; margin-bottom: 1rem;'>Lovely Shane P. Ong</h3>
    <p style='color: #ffffff; margin-bottom: 0.5rem;'>BS Computer Science Student | Full-Stack Developer</p>
    <p style='color: #ffffff; font-size: 0.9rem;'>
    Made with 💜 using Streamlit • © 2025 Lovely Shane P. Ong
    </p>
</div>
""", unsafe_allow_html=True)