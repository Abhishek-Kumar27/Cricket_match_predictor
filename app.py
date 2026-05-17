import streamlit as st
import pickle
import pandas as pd

# Improved IPL theme colors for better readability
IPL_BG = "#f5f6fa"         # Light background
CARD_BG = "#ffffff"        # White card background
PRIMARY = "#1a237e"        # Deep blue for headings
ACCENT = "#e94560"         # IPL accent (red-pink)
TEXT = "#222831"           # Dark text
HEADER = "#ffd700"         # Gold for headers

st.set_page_config(
    page_title="IPL Win Predictor",
    page_icon="🏏",
    layout="centered",
    initial_sidebar_state="auto"
)

# Custom CSS for styling
st.markdown(f"""
    <style>
        body {{
            background-color: {IPL_BG};
        }}
        .stApp {{
            background-color: {IPL_BG};
        }}
        .block-container {{
            background-color: {CARD_BG};
            border-radius: 20px;
            padding: 2rem;
        }}
        .css-18e3th9 {{
            background-color: {CARD_BG} !important;
            border-radius: 20px;
        }}
        .stButton>button {{
            background-color: {PRIMARY};
            color: {HEADER};
            font-weight: bold;
            border-radius: 10px;
            padding: 0.5em 2em;
            font-size: 1.2em;
            border: 2px solid {ACCENT};
        }}
        .stButton>button:hover {{
            background-color: {ACCENT};
            color: {CARD_BG};
        }}
        .stSelectbox>div>div>div>div {{
            color: {PRIMARY};
        }}
        .stNumberInput>div>input {{
            background-color: #f0f0f0;
            color: {PRIMARY};
        }}
        h1, h2, h3, h4, h5, h6 {{
            color: {PRIMARY};
            text-align: center;
        }}
        .st-bb, .st-cq, .st-cx, .st-cy {{
            background-color: {CARD_BG} !important;
        }}
    </style>
""", unsafe_allow_html=True)

teams = [
    'Sunrisers Hyderabad', 'Mumbai Indians', 'Royal Challengers Bangalore',
    'Kolkata Knight Riders', 'Kings XI Punjab', 'Chennai Super Kings',
    'Rajasthan Royals', 'Delhi Capitals'
]

cities = [
    'Bangalore', 'Chandigarh', 'Delhi', 'Mumbai', 'Kolkata', 'Jaipur',
    'Hyderabad', 'Chennai', 'Cape Town', 'Durban',
    'Centurion','Johannesburg',
    'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
    'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
    'Bengaluru', 'Indore', 'Dubai',  'Navi Mumbai',
    'Guwahati', 'Mohali'
]

with open('pipe.pkl', 'rb') as f:
    pipe = pickle.load(f)

st.markdown(
    f"<h1 style='color:{PRIMARY};text-shadow:2px 2px 8px {ACCENT};'>🏏 IPL Win Predictor</h1>",
    unsafe_allow_html=True
)
st.markdown(
    f"<h4 style='color:{TEXT};text-align:center;'>Predict the winning probability of your favorite IPL team in real time!</h4>",
    unsafe_allow_html=True
)

st.markdown("---")

# with st.container():
#     col1, col2 = st.columns(2)
#     with col1:
#         batting_team = st.selectbox('Select the Batting Team', sorted(teams), key="batting")
#     with col2:
#         bowling_team = st.selectbox('Select the Bowling Team', sorted(teams), key="bowling")

#     selected_city = st.selectbox('Select the City', sorted(cities), key="city")
#     target = st.number_input('Enter the Target Score', min_value=1, max_value=300, value=150, step=1)
# with st.container():
#     col1, col2 = st.columns(2)
#     with col1:
#         batting_team = st.selectbox('Select the Batting Team', sorted(teams), key="batting")
#     with col2:
#         bowling_team = st.selectbox('Select the Bowling Team', sorted(teams), key="bowling")

#     if batting_team == bowling_team:
#         st.error("⚠️ Invalid team selection! Batting and Bowling teams cannot be the same.")
#     else:
#         selected_city = st.selectbox('Select the City', sorted(cities), key="city")
#         target = st.number_input('Enter the Target Score', min_value=1, max_value=300, value=150, step=1)

#     col3, col4, col5 = st.columns(3)
#     with col3:
#         score = st.number_input('Current Score', min_value=0, max_value=300, value=0, step=1)
#     with col4:
#         overs = st.number_input('Overs Completed', min_value=0.0, max_value=20.0, value=5.0, step=0.1)
        
#     with col5:
#         wickets = st.number_input('Wickets ', min_value=0, max_value=10, value=2, step=1)

# st.markdown("---")


# if st.button('🎯 Predict Probability'):
#     # Division by zero protection
#     if overs == 0 or (120 - (overs * 6)) == 0:
#         st.error("Overs must be greater than 0 and balls left must be positive.")
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        batting_team = st.selectbox('Select the Batting Team', sorted(teams), key="batting")
    with col2:
        bowling_team = st.selectbox('Select the Bowling Team', sorted(teams), key="bowling")

    selected_city = st.selectbox('Select the City', sorted(cities), key="city")
    target = st.number_input('Enter the Target Score', min_value=1, max_value=300, value=150, step=1)

    col3, col4, col5 = st.columns(3)
    with col3:
        score = st.number_input('Current Score', min_value=0, max_value=300, value=0, step=1)
    with col4:
        overs = st.number_input('Overs Completed', min_value=0.0, max_value=20.0, value=5.0, step=0.1)
    with col5:
        wickets = st.number_input('Wickets', min_value=0, max_value=10, value=2, step=1)

st.markdown("---")

if st.button('🎯 Predict Probability'):
    if batting_team == bowling_team:
        st.error("⚠️ Invalid team selection! Batting and Bowling teams cannot be the same.")
    elif overs == 0 or (120 - (overs * 6)) == 0:
        st.error("Overs must be greater than 0 and balls left must be positive.")
    # else:
    #     # your prediction logic here
    #     pass
    else:
        
        runs_left = target - score
        balls_left = 120 - (overs * 6)
        wickets_left = 10 - wickets
        crr = score / overs if overs > 0 else 0
        rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

        input_df = pd.DataFrame({
            'batting_team': [batting_team],
            'bowling_team': [bowling_team],
            'city': [selected_city],
            'runs_left': [runs_left],
            'balls_left': [balls_left],
            'wickets': [wickets_left],
            'total_runs_x': [target],
            'crr': [crr],
            'rrr': [rrr]
        })

        try:
            result = pipe.predict_proba(input_df)
            loss = result[0][0]
            win = result[0][1]

            st.markdown(
                f"""
                <div style="background-color:{CARD_BG};padding:2em;border-radius:20px;text-align:center;box-shadow:0 4px 24px #bdbdbd;">
                    <h2 style="color:{PRIMARY};margin-bottom:1.5em;">Winning Probability</h2>
                    <div style="display:flex;justify-content:center;gap:2em;flex-wrap:wrap;">
                        <div style="background:linear-gradient(135deg,{ACCENT},#ffb347);padding:1.5em 2.5em;border-radius:15px;box-shadow:0 2px 12px #e9456060;">
                            <h3 style="color:{HEADER};margin-bottom:0.5em;">{batting_team}</h3>
                            <h1 style="color:{CARD_BG};font-size:3em;margin:0;">{round(win*100, 2)}%</h1>
                        </div>
                        <div style="background:linear-gradient(135deg,{PRIMARY},#64b5f6);padding:1.5em 2.5em;border-radius:15px;box-shadow:0 2px 12px #0f346060;">
                            <h3 style="color:{HEADER};margin-bottom:0.5em;">{bowling_team}</h3>
                            <h1 style="color:{CARD_BG};font-size:3em;margin:0;">{round(loss*100, 2)}%</h1>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        except Exception as e:
            st.error(f"Prediction failed: {e}")

st.markdown(
    f"<div style='text-align:center;color:{PRIMARY};margin-top:2em;font-size:1.1em;'>Made by Abhishek & Manish <span style='color:{ACCENT};font-size:1.2em;'> </span> . </div>",
    unsafe_allow_html=True
)