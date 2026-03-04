import re
import streamlit as st

from core.prompts import (
    SYSTEM_PROMPT,
    first_question_prompt,
    followup_question_prompt,
)

from core.llm_client import call_llm
from config import (
    MAX_QUESTIONS_PER_TECH,
    MAX_FRESHER_QUESTIONS,
    MAX_EXPERIENCED_QUESTIONS,
    MAX_TECH_STACK_SIZE,
    MAX_QUESTIONS_OVERALL
)

# -------------------------------------------------------
# Safe Dictionary Helper
# -------------------------------------------------------

def safe_get(d, key, default=None):
    if not isinstance(d, dict):
        return default
    return d.get(key, default)

# -------------------------------------------------------
# Tech Stack Cleaner
# -------------------------------------------------------

def clean_tech_text(text):

    if not text:
        return ["General Technical Knowledge"]

    text = re.sub(r"[^a-zA-Z0-9,#+ ]", "", str(text))

    tech_list = re.split(r"[,#]", text)

    tech_list = [
        t.strip().title()
        for t in tech_list
        if len(t.strip()) > 0
    ]

    if not tech_list:
        return ["General Technical Knowledge"]

    return tech_list[:MAX_TECH_STACK_SIZE]

# -------------------------------------------------------
# Question Limit Logic
# -------------------------------------------------------

def get_max_questions(candidate):

    return (
        MAX_FRESHER_QUESTIONS
        if safe_get(candidate, "is_fresher", False)
        else MAX_EXPERIENCED_QUESTIONS
    )

# -------------------------------------------------------
# Interview Initialization
# -------------------------------------------------------

def start_interview(state):

    interview = state.setdefault("interview", {})
    candidate = state.get("candidate", {})

    raw_stack = candidate.get("tech_stack", "")

    tech_list = clean_tech_text(raw_stack)

    interview.update({
        "tech_list": tech_list,
        "current_tech_index": 0,
        "questions_on_current": 0,
        "total_questions": 0,
        "history": [],
        "technical_done": False,
        "asked_topics": set()
    })

    return generate_question(state)

# -------------------------------------------------------
# Question Generator
# -------------------------------------------------------

def generate_question(state, candidate_answer=None):

    interview = state.setdefault("interview", {})
    candidate = state.setdefault("candidate", {})

    tech_list = interview.get("tech_list", ["Technology"])

    # Safety counters
    interview.setdefault("questions_on_current", 0)
    interview.setdefault("current_tech_index", 0)
    interview.setdefault("total_questions", 0)

    # HARD STOP GUARD
    if interview["total_questions"] >= MAX_QUESTIONS_OVERALL:
        interview["technical_done"] = True
        return None

    max_allowed = get_max_questions(candidate)

    if interview["total_questions"] >= max_allowed:
        interview["technical_done"] = True
        return None

    # Tech rotation logic
    if interview["questions_on_current"] >= MAX_QUESTIONS_PER_TECH:

        if interview["current_tech_index"] < len(tech_list) - 1:
            interview["current_tech_index"] += 1
            interview["questions_on_current"] = 0

    index = min(
        interview["current_tech_index"],
        len(tech_list) - 1
    )

    current_tech = tech_list[index]

    candidate_name = candidate.get("first_name", "Candidate")

    is_first_question = interview["questions_on_current"] == 0

    # Prompt selection
    if is_first_question:

        asked_topics = interview.setdefault("asked_topics", set())

        if current_tech in asked_topics:
            current_tech = "Advanced " + current_tech

        asked_topics.add(current_tech)

        prompt = first_question_prompt(
            candidate_name,
            current_tech,
            candidate.get("is_fresher", False),
        )

    else:

        prompt = followup_question_prompt(
            candidate_name,
            current_tech,
            candidate_answer or "Explain more about your previous answer."
        )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]

    question = call_llm(messages)

    # Safe counter updates
    interview["questions_on_current"] += 1
    interview["total_questions"] += 1

    return question

# -------------------------------------------------------

def process_answer(state, user_input):

    interview = state.setdefault("interview", {})

    interview.setdefault("history", []).append(user_input)

    return generate_question(state, user_input)

# -------------------------------------------------------

def generate_system_design_question(state):

    return "How would you design a scalable notification system supporting millions of users?"

# -------------------------------------------------------

def generate_behavioral_question(state):

    return "Describe a challenging team situation you handled professionally."