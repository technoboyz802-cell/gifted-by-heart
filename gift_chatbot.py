import streamlit as st
import random

# ------------------- Gift Data -------------------
gift_data = {
    "Father": {
        "Birthday": {
            "Music": {
                "₹0–500": ["Music-themed keychain", "Mini portable harmonica", "Earphone organizer"],
                "₹500–1,500": ["Band T-shirt", "Small Bluetooth speaker", "Vinyl record"],
                "₹1,500–3,000": ["Wired headphones", "Music trivia card game", "Guitar pick set"],
                "₹3,000–5,000": ["Bluetooth speaker (mid-range)", "Compact keyboard", "Portable karaoke mic"],
                "₹5,000–10,000": ["Entry-level guitar", "Premium headphones", "Music subscription (6 months)"],
                "₹10,000–20,000": ["Digital piano (basic)", "Wireless noise-cancel headphones", "High-quality record player"],
                "₹20,000–30,000": ["Home speaker system", "Advanced keyboard", "Smart music assistant device"],
                "₹30,000–50,000": ["Premium turntable", "Studio monitor headphones", "Music recording kit"],
                "₹50,000–1L": ["Professional guitar", "Home audio system", "High-end wireless speaker"],
                "₹1L+": ["Private music lessons (online/in-person)", "Luxury vinyl collection", "Custom home music setup"]
            },
            "Sports & Fitness": {
                "₹0–500": ["Mini resistance band set", "Sports wristbands", "Water bottle"],
                "₹500–1,500": ["Jump rope", "Fitness gloves", "Yoga mat (basic)"],
                "₹1,500–3,000": ["Dumbbell set (small)", "Mini basketball", "Hand grip set"],
                "₹3,000–5,000": ["Badminton set", "Sports socks set", "Portable gym kit"],
                "₹5,000–10,000": ["Running shoes", "Premium water bottle", "Fitness tracker (mid-range)"],
                "₹10,000–20,000": ["Sports jacket", "Dumbbell set (advanced)", "Gym bag (premium)"],
                "₹20,000–30,000": ["Branded football", "Smart jump rope", "Premium sports shoes"],
                "₹30,000–50,000": ["Tennis racket set", "Track jacket", "Gym membership (6 months)"],
                "₹50,000–1L": ["Premium bicycle", "Sports smartwatch", "High-end football"],
                "₹1L+": ["International adventure trip", "Premium gym equipment", "Personal fitness trainer session"]
            },
            "General": {
                "₹0–500": ["Keychain", "Mini diary", "Greeting card"],
                "₹500–1,500": ["Customized mug", "Plush toy", "Chocolate set"],
                "₹1,500–3,000": ["Personalized photo frame", "Small backpack", "Candle set"],
                "₹3,000–5,000": ["Bluetooth mini speaker", "Designer wallet", "Branded sunglasses"],
                "₹5,000–10,000": ["Premium backpack", "Smartwatch (basic)", "Perfume gift set"],
                "₹10,000–20,000": ["Entry-level tablet", "Fashion accessory set", "Weekend adventure package"],
                "₹20,000–30,000": ["Mid-range smartphone", "Designer shoes", "Branded watch"],
                "₹30,000–50,000": ["Laptop (basic)", "Premium designer jewelry", "Short international trip"],
                "₹50,000–1L": ["Luxury watch", "High-end smartphone", "Premium backpack"],
                "₹1L+": ["International luxury trip", "Diamond jewelry", "Luxury shopping experience"]
            }
        },
        "Father’s Day": {
            "Music": {
                "₹0–500": ["Music note fridge magnets", "Mini tambourine", "Pocket harmonica"],
                "₹500–1,500": ["Music-themed socks", "Music mug set", "Small bluetooth speaker"],
                "₹1,500–3,000": ["Guitar capo set", "Drum practice pad", "Music puzzle book"],
                "₹3,000–5,000": ["Mid-range bluetooth headphones", "Compact keyboard", "Karaoke mic"],
                "₹5,000–10,000": ["Acoustic guitar (starter)", "Premium mini speaker", "Sheet music collection"],
                "₹10,000–20,000": ["Digital drum pad", "Studio monitor headphones", "Entry-level keyboard"],
                "₹20,000–30,000": ["Smart music assistant", "Advanced guitar kit", "Home recording microphone"],
                "₹30,000–50,000": ["Premium turntable with Bluetooth", "MIDI controller", "Audio interface kit"],
                "₹50,000–1L": ["Professional audio speaker", "Home sound system", "Electric guitar"],
                "₹1L+": ["Private in-home music class", "High-end recording setup", "Custom acoustic guitar"]
            },
            "Gardening/Outdoor": {
                "₹0–500": ["Seed starter kit", "Small watering spray", "Mini succulent pot"],
                "₹500–1,500": ["Garden hand tools set", "Plant markers", "Small hanging plant"],
                "₹1,500–3,000": ["Indoor bonsai kit", "Garden kneeling pad", "Decorative plant pot set"],
                "₹3,000–5,000": ["Outdoor solar garden lights", "Herb growing kit", "Hanging planter set"],
                "₹5,000–10,000": ["Small outdoor fountain", "Gardening apron set", "Planter box"],
                "₹10,000–20,000": ["Hydroponic indoor garden", "Smart plant sensor", "Advanced garden tool kit"],
                "₹20,000–30,000": ["Patio planter set", "Premium garden gloves", "Outdoor bench with planter"],
                "₹30,000–50,000": ["Garden tool storage rack", "Vertical planter wall", "Premium plant collection"],
                "₹50,000–1L": ["Garden landscaping service", "Large bonsai tree", "Automatic irrigation system"],
                "₹1L+": ["Complete garden makeover", "Outdoor gazebo", "Luxury garden lighting set"]
            }
        }
    }
}

# ------------------- Custom CSS for Pastel Theme -------------------
st.markdown("""
    <style>
/* Importing Poppins font from Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap');

/* General Page Styling */
.stApp {
    background-color: #f8f8f1; /* pale linen background */
    font-family: 'Poppins', sans-serif;
}

/* Title Styling */
h1 {
    color: #C3B1E1; /* Pastel purple */
    background: #ff8080; /* Gradient: pastel purple to pastel pink */
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    font-weight: bold;
    margin-bottom: 20px;
}

# /* Chat Container */
# .chat-container {
#     background-color: #E6F0FA; /* Pastel blue */
#     border-radius: 15px;
#     padding: 15px;
#     box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
#     max-height: 500px;
#     overflow-y: auto;
#     margin-bottom: 20px;
# }

/* Bot Message Styling */
.bot-message {
    background-color: #FFFFF0; /* Pastel ivory for bot */
    color: #1E3A8A; /* Dark blue text for contrast */
    border-radius: 15px;
    padding: 10px 15px;
    margin: 8px;
    max-width: 70%;
    display: inline-block;
    text-align: left;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
    clear: both;
}

/* User Message Styling */
.user-message {
    background-color: #ffffcc; /* Pastel brown for user */
    color: #4A044E; /* Dark purple text for contrast */
    border-radius: 15px;
    padding: 10px 15px;
    margin: 8px;
    max-width: 70%;
    display: inline-block;
    text-align: right;
    float: right;
    clear: both;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
}

/* Input Box Styling */
.stTextInput > div > div > input {
    background-color: #F3E8FF; /* Pastel purple */
    border: 2px solid #D8B4FE; /* Slightly darker pastel purple */
    border-radius: 10px;
    padding: 10px;
    color: #4A044E; /* Dark purple text */
}

/* Placeholder Styling */
.stTextInput > div > div > input::placeholder {
    color: #A78BFA; /* Lighter pastel purple */
}

/* Button Styling (for submit action) */
.stButton > button {
    background-color: #F5C2E7; /* Pastel pink */
    color: #4A044E; /* Dark purple */
    border: none;
    border-radius: 10px;
    padding: 8px 15px;
    cursor: pointer;
}

.stButton > button:hover {
    background-color: #F9A8D4; /* Slightly darker pastel pink */
}

/* Scrollbar Styling */
.chat-container::-webkit-scrollbar {
    width: 8px;
}

.chat-container::-webkit-scrollbar-thumb {
    background-color: #D8B4FE; /* Pastel purple */
    border-radius: 10px;
}

.chat-container::-webkit-scrollbar-track {
    background: #E6F0FA; /* Pastel blue */
}
</style>
""", unsafe_allow_html=True)

# ------------------- Chatbot UI -------------------
st.set_page_config(page_title="Gift Chatbot", layout="centered")

st.title("Gift Genie")

# ------------------- Session State -------------------
if "step" not in st.session_state:
    st.session_state.step = 0
if "relation" not in st.session_state:
    st.session_state.relation = None
if "occasion" not in st.session_state:
    st.session_state.occasion = None
if "hobby" not in st.session_state:
    st.session_state.hobby = None
if "budget" not in st.session_state:
    st.session_state.budget = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [("Bot", "Hi 👋! Type 'gift' and I’ll help you find the perfect gift.")]
if "user_input" not in st.session_state:
    st.session_state.user_input = ""

# ------------------- Chat Display -------------------
st.markdown("### Genie is here 🧞 – What wish shall I grant today? 💬", unsafe_allow_html=True)
st.markdown('<div class="chat-container">', unsafe_allow_html=True)
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(
            f'<div class="user-message">🌈 {message}</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="bot-message">🤖 {message}</div>',
            unsafe_allow_html=True
        )
st.markdown('</div>', unsafe_allow_html=True)

# ------------------- Input Handler ------------------- 
def process_input():
    user_input = st.session_state.user_input.strip()
    if not user_input:
        return

    st.session_state.chat_history.append(("You", user_input))

    # Step 0: Start
    if st.session_state.step == 0 and "gift" in user_input.lower():
        st.session_state.chat_history.append(("Bot", "Great! Who is the gift for? (e.g., Father)"))
        st.session_state.step = 1

    # Step 1: Relation
    elif st.session_state.step == 1:
        relation = user_input.title()
        if relation in gift_data:
            st.session_state.relation = relation
            st.session_state.chat_history.append(("Bot", f"Got it! Gift is for *{relation}* 🎉. What’s the occasion? (e.g., Birthday, Father’s Day)"))
            st.session_state.step = 2
        else:
            st.session_state.chat_history.append(("Bot", "Sorry, I only have data for Father right now. Please type 'Father'."))

    # Step 2: Occasion
    elif st.session_state.step == 2:
        occasion = user_input.title()
        if occasion in gift_data[st.session_state.relation]:
            st.session_state.occasion = occasion
            st.session_state.chat_history.append(("Bot", f"Nice! Occasion: *{occasion}* 🎂. What’s the hobby or interest?"))
            st.session_state.step = 3
        else:
            st.session_state.chat_history.append(("Bot", f"Please type a valid occasion: {', '.join(gift_data[st.session_state.relation].keys())}"))

    # Step 3: Hobby
    elif st.session_state.step == 3:
        hobby = user_input
        if hobby in gift_data[st.session_state.relation][st.session_state.occasion]:
            st.session_state.hobby = hobby
            budgets = list(gift_data[st.session_state.relation][st.session_state.occasion][hobby].keys())
            st.session_state.chat_history.append(("Bot", f"Perfect! Hobby: *{hobby}* 🎨. Choose a budget: {', '.join(budgets)}"))
            st.session_state.step = 4
        else:
            st.session_state.chat_history.append(("Bot", f"Please choose a valid hobby from: {', '.join(gift_data[st.session_state.relation][st.session_state.occasion].keys())}"))

    # Step 4: Budget
    elif st.session_state.step == 4:
        budget = user_input
        if budget in gift_data[st.session_state.relation][st.session_state.occasion][st.session_state.hobby]:
            st.session_state.budget = budget
            suggestion = random.choice(
                gift_data[st.session_state.relation][st.session_state.occasion][st.session_state.hobby][budget]
            )
            st.session_state.chat_history.append(
                ("Bot", f"For {st.session_state.relation}’s {st.session_state.occasion}, Hobby: {st.session_state.hobby}, Budget {budget}, I suggest: *{suggestion}* 🎁")
            )
            st.session_state.step = 0  # Reset
        else:
            st.session_state.chat_history.append(("Bot", "Please enter a valid budget option."))

    # Clear input safely
    st.session_state.user_input = ""
    st.rerun()

# ------------------- Input Box -------------------
st.text_input(
    "💬 Type your message here:",
    key="user_input",
    placeholder="Start by typing 'gift'...",
    on_change=process_input
)