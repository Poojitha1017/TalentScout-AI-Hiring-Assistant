from datetime import datetime
import re

from core.interview_engine import (
    start_interview,
    process_answer,
    generate_system_design_question,
    generate_behavioral_question,
)

from utils.validators import (
    valid_email,
    valid_name,
    extract_full_name,
    parse_experience,
    clean_tech_stack,
)

# =====================================================
# Helper Functions
# =====================================================

def extract_name_parts(full_name):
    parts = full_name.strip().split()
    if len(parts) == 1:
        return parts[0].capitalize(), parts[0].capitalize()
    return parts[0].capitalize(), parts[-1].capitalize()


def get_time_based_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"
    return "Good evening"


def is_exit_keyword(text):
    if not text:
        return False

    exit_words = {
        "bye", "exit", "quit", "thank you", "thanks",
        "goodbye", "stop", "end interview",
        "no questions", "nothing"
    }

    text = text.lower()
    return any(word in text for word in exit_words)


# =====================================================
# STRICT TIMELINE CHECK
# =====================================================

def detect_timeline_conflict(text):
    text_lower = text.lower()

    exp_match = re.search(r'(\d+)\s+year', text_lower)
    grad_match = re.search(r'graduated\s+in\s+(\d{4})', text_lower)
    studying_now = "currently in" in text_lower or "2nd year" in text_lower

    if exp_match and grad_match:
        exp_years = int(exp_match.group(1))
        grad_year = int(grad_match.group(1))

        current_year = datetime.now().year
        possible_experience = current_year - grad_year

        if exp_years > possible_experience:
            return True

    if exp_match and studying_now:
        exp_years = int(exp_match.group(1))
        if exp_years >= 5:
            return True

    return False


# =====================================================
# RELEVANCE CHECK
# =====================================================

def is_relevant_answer(question, answer):
    question_words = set(question.lower().split())
    answer_words = set(answer.lower().split())
    overlap = question_words.intersection(answer_words)
    return len(overlap) >= 3


# =====================================================
# MAIN FLOW HANDLER
# =====================================================

def handle_stage(stage, user_input, state):

    candidate = state.setdefault("candidate", {})
    interview = state.setdefault("interview", {})

    interview.setdefault("technical_question_count", 0)
    interview.setdefault("project_question_count", 0)
    interview.setdefault("irrelevant_answer_count", 0)

    # =====================================================
    # Greeting
    # =====================================================

    if stage == "greeting":
        state["stage"] = "collect_name"
        return f"{get_time_based_greeting()}. Welcome to TalentScout. May I know your full name?"

    # =====================================================
    # Name
    # =====================================================

    if stage == "collect_name":
        name = extract_full_name(user_input)

        if not name or not valid_name(name):
            return "Please enter your full name (first and last name)."

        first, last = extract_name_parts(name)

        candidate["full_name"] = name
        candidate["first_name"] = first
        candidate["last_name"] = last

        state["stage"] = "collect_email"
        return f"Thank you, {first}. Please provide your email address."

    # =====================================================
    # Email
    # =====================================================

    if stage == "collect_email":
        if not valid_email(user_input):
            return "Please enter a valid email address."

        candidate["email"] = user_input
        state["stage"] = "collect_phone"
        return "Thank you. Please provide your phone number."

    # =====================================================
    # Phone Number
    # =====================================================

    if stage == "collect_phone":
        phone = user_input.strip()

        if not re.match(r'^\+?\d{7,15}$', phone):
            return "Please enter a valid phone number (7–15 digits, optional + prefix)."

        candidate["phone"] = phone
        state["stage"] = "collect_location"
        return "Thank you. Could you share your current location (City, Country)?"

    # =====================================================
    # Location
    # =====================================================

    if stage == "collect_location":
        location = user_input.strip()

        if len(location) < 2:
            return "Please enter a valid location (City, Country)."

        candidate["location"] = location
        state["stage"] = "collect_position"
        return "What position(s) are you applying for?"

    # =====================================================
    # Desired Position
    # =====================================================

    if stage == "collect_position":
        position = user_input.strip()

        if len(position) < 2:
            return "Please enter at least one desired position."

        candidate["desired_position"] = position
        state["stage"] = "collect_background"
        return "Great. Could you walk me through your qualifications and professional experience?"

    # =====================================================
    # Background
    # =====================================================

    if stage == "collect_background":
        exp = parse_experience(user_input)

        if exp is None:
            return "Please clearly mention your years of experience (e.g., 2 years, fresher, 0 years)."

        if detect_timeline_conflict(user_input):
            state["completed"] = True
            return (
                "There appears to be inconsistent academic and professional information. "
                "We cannot proceed further."
            )

        candidate["experience_years"] = exp
        candidate["background_raw"] = user_input

        state["stage"] = "collect_tech"
        return "Thank you. Kindly list your primary technologies and key skills (comma-separated)."

    # =====================================================
    # Tech Stack
    # =====================================================

    if stage == "collect_tech":
        tech_list = clean_tech_stack(user_input)

        if not tech_list:
            return "Please provide at least one valid skill."

        candidate["tech_stack"] = tech_list
        state["stage"] = "technical_interview"
        return start_interview(state)

    # =====================================================
    # Technical Interview (3 Questions Max)
    # =====================================================

    if stage == "technical_interview":

        current_question = interview.get("last_question")

        if current_question and not is_relevant_answer(current_question, user_input):

            interview["irrelevant_answer_count"] += 1

            if interview["irrelevant_answer_count"] == 1:
                return "Your response seems unrelated to the question. Could you address the original technical problem?"

            interview["technical_question_count"] += 1
            interview["irrelevant_answer_count"] = 0

        else:
            interview["technical_question_count"] += 1
            interview["irrelevant_answer_count"] = 0

        response = process_answer(state, user_input)

        if interview["technical_question_count"] >= 3:
            state["stage"] = "project_phase"
            return "You've demonstrated solid technical understanding. Could you walk me through a project you've worked on recently?"

        return response

    # =====================================================
    # Project Phase
    # =====================================================

    if stage == "project_phase":

        interview["project_question_count"] += 1

        if interview["project_question_count"] == 1:
            return "What were the biggest technical challenges in that project, and how did you overcome them?"

        state["stage"] = "system_design"
        return "Thank you. Let’s move into a system design discussion."

    # =====================================================
    # System Design
    # =====================================================

    if stage == "system_design":
        state["stage"] = "behavioral"
        return generate_system_design_question(state)

    # =====================================================
    # Behavioral
    # =====================================================

    if stage == "behavioral":
        state["stage"] = "closing"
        return generate_behavioral_question(state)

    # =====================================================
    # Closing
    # =====================================================
    # =====================================================
    # Closing
    # =====================================================

    if stage == "closing":

        if is_exit_keyword(user_input):
            state["completed"] = True
            return (
                "Thank you again for your time today.\n\n"
                "Our recruitment team will review your responses and contact you regarding next steps."
            )

        return "Thank you. Our team will connect with you regarding next steps."

    return "Invalid stage."