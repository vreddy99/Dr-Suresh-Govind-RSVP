import streamlit as st
import os
import pandas as pd
from datetime import datetime

# 1. Page Configuration & Title Styling
st.set_page_config(
    page_title="Secrets to Living a Happy & Stress-Free Life",
    page_icon="✨",
    layout="centered"
)

# Custom CSS for modern typography, layout grids, and spacing
st.markdown("""
    <style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1E3A8A;
        line-height: 1.2;
        margin-bottom: 10px;
    }
    .sub-title {
        font-size: 1.2rem;
        color: #4B5563;
        margin-bottom: 25px;
    }
    .section-header {
        font-size: 1.7rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-top: 30px;
        margin-bottom: 15px;
    }
    .card-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #1E3A8A;
    }
    .footer-text {
        font-size: 0.9rem;
        color: #6B7280;
        text-align: center;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Section 1: Hero Header (Above the Fold)
st.markdown('<h1 class="main-title">Struggling to Keep Your Peace in a Chaotic World?</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Join us for a refreshing, inspiring, and laughter-filled public guest lecture with global speaker Dr. Suresh Govind. Discover down-to-earth, universal spiritual tools to manage daily stress, protect your mental clarity, and live with genuine joy.</p>', unsafe_allow_html=True)

# Main Speaker Image Asset Handling
image_path = "Dr_Suresh_Govind_High_Res.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True)
else:
    st.info("💡 [Image file not detected yet. Ensure Dr_Suresh_Govind_High_Res.png is in this folder]")

st.markdown("---")

# 3. Section 2: Why This Event is Different (Value Grid)
st.markdown('<h2 class="section-header">Why This Event is Different</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<p class="card-title">🤝 Universally Welcome</p>', unsafe_allow_html=True)
    st.write("This free public community event is open to individuals of all faiths and backgrounds. No prior experience needed.")

with col2:
    st.markdown('<p class="card-title">😄 Laughter & Logic</p>', unsafe_allow_html=True)
    st.write("Dr. Govind masterfully bridges profound, universal truths with lighthearted humor and deeply relatable storytelling.")

with col3:
    st.markdown('<p class="card-title">🛠️ Practical Tools</p>', unsafe_allow_html=True)
    st.write("Walk away with simple, actionable frameworks to actively measure and improve your daily peace and home harmony.")

st.markdown("---")

# 4. Section 3: Meet the Speaker (Credibility Frame)
st.markdown('<h2 class="section-header">Meet the Speaker</h2>', unsafe_allow_html=True)
st.markdown("""
**Dr. Suresh Govind** is a distinguished professor, former Head of the Department of Parasitology at the Faculty of Medicine, University of Malaya, and a member of the Prasanthi Council overseeing worldwide activities of the Sri Sathya Sai International Organization. 

Having mentored over a hundred graduate and doctoral students and authored chapters for the World Health Organization, he seamlessly blends a rigorous scientific mind with a deeply compassionate, universal spiritual outlook. For over three decades, he has traveled globally, captivating international audiences with his characteristic wit, warmth, and practical roadmaps for personal self-transformation.
""")

st.markdown("---")

# 5. Section 4: The RSVP Engine (Data Capture Form)
st.markdown('<h2 class="section-header">Save Your Spot (Admission is Free)</h2>', unsafe_allow_html=True)

with st.form(key="registration_form", clear_on_submit=True):
    full_name = st.text_input("Full Name*", placeholder="John Doe")
    email = st.text_input("Email Address*", placeholder="john@example.com")
    
    # Updated Matrix Options featuring real data from your event flyers
    event_location = st.radio(
        "Select Your Event Location*",
        options=[
            "Chicagoland Area — Tuesday, May 26 at 7:00 PM (Sathya Sai Spiritual Community Center, Northlake, IL)",
            "Metro Detroit Area — Thursday, May 28 at 7:30 PM (Nardin Park United Methodist, Farmington Hills, MI)"
        ]
    )
    
    user_question = st.text_area(
        "Submit a Question for the Q&A (Optional)", 
        placeholder="What is your biggest daily challenge with managing stress or keeping a calm mind?"
    )
    
    submit_button = st.form_submit_button(label="CONFIRM MY REGISTRATION")

# Automation Logic for Form Submission
if submit_button:
    if not full_name or not email:
        st.error("❌ Please fill out all required fields (*) to secure your seat.")
    else:
        # Create data layout block
        new_data = {
            "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
            "Full Name": [full_name],
            "Email": [email],
            "Location": [event_location],
            "Q&A Question": [user_question]
        }
        new_df = pd.DataFrame(new_data)
        
        # Output directory filename
        csv_filename = "registrations.csv"
        
        # Run append logic to local dataset
        if not os.path.isfile(csv_filename):
            new_df.to_csv(csv_filename, index=False)
        else:
            new_df.to_csv(csv_filename, mode='a', header=False, index=False)
            
        # Clean UI Overlay Confirmation State
        st.success(f"🎉 Thank you, {full_name}! Your free seat has been reserved.")
        st.markdown(f"""
        > **Your Selected Event:** {event_location}  
        >   
        > *Please arrive 15 minutes early for parking and seating. We look forward to welcoming you there!*
        """)

# 6. Section 5: Footer & Operations Info
st.markdown("""
    <div class="footer-text">
        <p>Presented as a free community service by the <b>Selfless Service Society</b> in coordination with local Sri Sathya Sai Baba Centers.</p>
        <p>Logistics or parking questions? Contact us at <b>(847) 452-2777</b></p>
    </div>
""", unsafe_allow_html=True)