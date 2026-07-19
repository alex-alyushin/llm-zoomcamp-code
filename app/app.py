import streamlit as st
from assistant import create_assistant

from db_save import save_conversation
from db_feedback import save_feedback

from judge import evaluate_relevance

assistant = create_assistant()

st.title("Course Assistant")
user_input = st.text_input("Enter your question:")

if st.button("Ask"):
    with st.spinner("Processing..."):
        answer = assistant.rag(user_input)
        st.success("Completed!")
        st.write(answer)

        call_record = assistant.last_call
        st.warning(f"Response time: {call_record.response_time:.2f}s")
        st.warning(f"Prompt tokens: {call_record.prompt_tokens}")
        st.warning(f"Completion tokens: {call_record.completion_tokens}")
        st.warning(f"Cost: ${call_record.cost:.4f}")

        conversation_id = save_conversation(call_record, user_input, "llm-zoomcamp")
        st.session_state.conversation_id = conversation_id

        relevance, explanation = evaluate_relevance(user_input, answer)
        st.write(f"Relevance: {relevance}")
        st.write(f"Explanation: {explanation}")

        save_feedback(
            conversation_id,
            "judge",
            relevance=relevance,
            explanation=explanation
        )

if "conversation_id" in st.session_state:
    col1, col2 = st.columns(2)

    with col1:
        if st.button("+1"):
            cid = st.session_state.conversation_id
            save_feedback(cid, "user", score=1)
            st.write("Thanks!")

    with col2:
        if st.button("-1"):
            cid = st.session_state.conversation_id
            save_feedback(cid, "user", score=-1)
            st.write("Thanks for the feedback!")
