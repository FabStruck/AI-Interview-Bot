import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("AI Interview Bot")

role = st.selectbox(
    "Select a role",
    ["Python Developer",
     "Data Analyst",
     "AI Engineer",
     "Data Scientist"
     ]
)

level = st.selectbox(
    "Level",
    ["Easy",
     "Medium",
     "Hard"]
                     )
if st.button(
    "Generate Question"
):
    prompt = f"""
    Generate two interview question for a {role} based on {level}.
    
    only return the question.
    one question per line.
    """

    response = (
        client.chat.completions.create(
            model =  "llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )
    )

    question = (
        response.choices[0].message.content.split("\n")
    )

    st.session_state["question"] = question

    st.write(question)

if "question" in st.session_state:

    st.subheader("Question 1")

    st.write(st.session_state["question"][0])

    answer1 = st.text_area("Your Answer for Question 1",
                           key="answer1")

    st.subheader("Question 2")

    st.write(st.session_state["question"][1])

    answer2 = st.text_area("Your Answer for Question 2",
                           key="answer2")

    if st.button("Evaluate Answer"):
        evaluation_prompt = f"""
        Question 1:
        {st.session_state["question"][0]}
        Candidate Answer 1: {answer1}
        
        Question 2:
        {st.session_state["question"][1]}
        Candidate Answer 2: {answer2}
        
        Evaluate both answers:
        1. Score out of 10
        2. Strengths
        3. Weaknesses
        4. Suggested Improvement
        5.Give average at the end of scores that you evaluated for answers.
        """

        evaluation = (
            client.chat.completions.create(
                model = "llama-3.3-70b-versatile",

                messages=[
                    {
                        "role":"user",
                        "content":evaluation_prompt
                    }
                ]
            )
        )

        feedback =(evaluation.choices[0].message.content)

        st.write(feedback)