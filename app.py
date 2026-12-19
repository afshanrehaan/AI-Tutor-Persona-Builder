import os
import streamlit as st

st.set_page_config(page_title="AI Tutor Persona Builder", page_icon="🎓", layout="centered")

st.title("🎓 AI Tutor Persona Builder")
st.caption("A friendly programming tutor that explains concepts and gives hints—not ready-made assignment answers.")

with st.sidebar:
    st.header("Build your tutor")
    learner_level = st.selectbox("Learning level", ["Beginner", "Intermediate", "Advanced"])
    language = st.selectbox("Programming language", ["Python", "Java", "C", "C++", "JavaScript"])
    style = st.selectbox("Explanation style", ["Simple step-by-step", "Example-based", "Short and exam-friendly"])
    hint_only = st.toggle("Hints-first mode", value=True)
    st.markdown("---")
    st.caption("AI mode works when an OpenAI API key is configured. Without a key, the app uses a small demo response.")

st.subheader("Ask your tutor")
topic = st.text_input("Topic", placeholder="e.g., Python loops")
question = st.text_area("What would you like to understand?", placeholder="Type your programming question here...")
submitted = st.button("Ask tutor", type="primary", use_container_width=True)

def demo_answer(topic, question, language, style, hint_only):
    topic_text = topic.strip() or "this topic"
    question_text = question.strip() or "the basic idea"
    if hint_only:
        return (
            f"### Let's learn {topic_text}\\n"
            f"**First hint:** Break the question into smaller parts. Identify the input, the operation, "
            f"and the expected output.\\n\\n"
            f"**Think about it:** What does the relevant {language} statement or concept do? "
            f"Try a tiny example with one or two values.\\n\\n"
            f"**Next step:** Write your attempt and test it. If you share your code, I can help you "
            f"understand the error and improve it without simply doing the whole assignment for you.\\n\\n"
            f"*Demo mode:* Add an API key to enable AI-generated explanations."
        )
    return (
        f"### {topic_text}\\n"
        f"You asked: {question_text}\\n\\n"
        f"Start with the basic idea, then look at a small example in {language}. "
        f"Test the example and change one value at a time to see what happens.\\n\\n"
        f"*Demo mode:* Add an API key to enable a personalized AI explanation."
    )

def ai_answer(topic, question, learner_level, language, style, hint_only):
    from openai import OpenAI
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    mode = "Give hints and guiding questions first; do not provide a complete assignment solution." if hint_only else "Explain the concept clearly and include a small illustrative example."
    prompt = f"""
You are a patient programming tutor for a {learner_level.lower()} student.
Programming language: {language}.
Explanation style: {style}.
{mode}
Use simple, age-appropriate language. Explain the concept, not just the final answer.
Topic: {topic}
Student question: {question}
"""
    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        input=prompt
    )
    return response.output_text

if submitted:
    if not question.strip():
        st.warning("Please type a question first.")
    else:
        with st.spinner("Your tutor is preparing an explanation..."):
            try:
                if os.getenv("OPENAI_API_KEY"):
                    answer = ai_answer(topic, question, learner_level, language, style, hint_only)
                    st.success("AI tutor response")
                else:
                    answer = demo_answer(topic, question, language, style, hint_only)
                    st.info("Demo response (no API key configured)")
                st.markdown(answer)
            except Exception as exc:
                st.error("The AI request could not be completed. Check your API key and internet connection.")
                st.caption(f"Technical detail: {exc}")

st.markdown("---")
st.caption("Student project prototype • AI Tutor Persona Builder")
