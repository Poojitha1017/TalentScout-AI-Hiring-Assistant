import streamlit as st


# =====================================================
# Session State Initialization
# =====================================================

def initialize_state():

    # ---------------- Stage ----------------
    st.session_state.setdefault("stage", "greeting")

    # ---------------- Chat History ----------------
    st.session_state.setdefault("messages", [])

    # ---------------- Candidate Info ----------------
    st.session_state.setdefault("candidate", {
    "full_name": None,
    "first_name": None,
    "last_name": None,
    "email": None,
    "phone": None,               # ✅ NEW
    "location": None,            # ✅ NEW
    "desired_position": None,    # ✅ NEW
    "experience_years": None,
    "background_raw": None,
    "is_fresher": None,
    "tech_stack": None,
})

    # ---------------- Interview Tracking ----------------
    st.session_state.setdefault("interview", {

        # Technology Flow
        "tech_list": [],
        "current_tech_index": 0,
        "questions_on_current": 0,

        # Question Counters
        "total_questions": 0,
        "technical_question_count": 0,
        "project_question_count": 0,

        # Phase Flags
        "technical_done": False,
        "project_phase_started": False,
        "system_design_done": False,      # ✅ ADDED
        "behavioral_done": False,
        "closing_started": False,
        "awaiting_final_close": False,    # ✅ ADDED

        # Name usage limiter
        "name_usage_count": 0,

        # Company probing (reserved for future extension)
        "company_name": None,
        "company_question_count": 0,

        # Conversation memory
        "history": []
    })

    # ---------------- Completion Flag ----------------
    st.session_state.setdefault("completed", False)