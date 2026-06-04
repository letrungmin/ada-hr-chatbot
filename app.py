import streamlit as st
import requests

st.set_page_config(page_title="Ada HR Assistant")
st.title("Ada HR Assistant")

st.sidebar.header("Simulation Settings")
user_role = st.sidebar.selectbox("Select Role", ["STAFF", "MANAGER", "ADMIN"])

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents..."):
            try:
                headers = {"x-user-role": user_role}
                payload = {"question": prompt}
                response = requests.post("http://127.0.0.1:8000/chat", json=payload, headers=headers)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "Error: No answer from server.")
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"API Error {response.status_code}: {response.text}")
            except Exception as e:
                import traceback
                traceback.print_exc()
                raise HTTPException(status_code=500, detail=str(e))