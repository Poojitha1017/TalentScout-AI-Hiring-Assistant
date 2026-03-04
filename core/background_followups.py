def company_followup_question(first_name, company, question_count=0):
    """
    Controls progressive probing like real interviewer.
    """

    if question_count == 0:
        return f"{first_name}, you mentioned that you worked at {company}. Could you briefly describe your role and core responsibilities there?"

    elif question_count == 1:
        return f"{first_name}, earlier you mentioned your experience at {company}. What were the most important technical skills or lessons you gained during your time there?"

    elif question_count == 2:
        return f"{first_name}, you spoke about your work at {company}. May I ask what motivated your decision to move on from that organization?"

    else:
        return None