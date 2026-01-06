import streamlit as st
import requests

st.title("Automation Function Executor")

prompt = st.text_input("Enter your command")

if st.button("Run"):
    res = requests.post(
        "http://localhost:8000/execute",
        json={"prompt": prompt}
    )
    st.write(res.json())

# import streamlit as st
# import requests

# st.title("Automation Function Executor")

# prompt = st.text_input("Enter your command", placeholder="Please enter a command to execute")

# if st.button("Run"):
#     if not prompt.strip():
#         st.warning("Please enter a command")
#     else:
#         with st.spinner("Executing command..."):
#             res = requests.post(
#                 "http://127.0.0.1:8000/execute",
#                 json={"prompt": prompt},
#                 timeout=30
#             )

#         if res.status_code == 200:
#             data = res.json()

#             st.success(f"Executed: {data.get('function')}")
#             st.write(data.get("description", "Command executed"))

#             # Optional: show details in expandable section
#             with st.expander("Execution details"):
#                 st.json(data)
#         else:
#             st.error("Execution failed")
