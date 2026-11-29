# # import streamlit as st
# # st.title("Hello Chai App")
# # st.subheader("Brewed with streamlit")
# # st.text("Welcome to your first interative app") #not prefer
# # st.write("Choose your fav. variety of chai")

# # chai=st.selectbox("Your fav chai:",["masala chai","lemon tea","adrak chai","kesar chai"])
# # st.write(f"Your choose {chai}.excellent choice")
# # st.success("your chai has been brewed")

# import streamlit as st
# # st.title("chai Maker app")

# # if st.button("Make Chai"):
# #     st.success("your chai is being brewed")

# # add_masala=st.checkbox("Add Masala")
# # if add_masala:
# #     st.write("Masala added to your chai")
# # tea_type=st.radio("pick your chai base: ",["Milk","Water","Almond Milk"])
# # st.write(f"Selected base {tea_type}")
# st.caption("This is a small caption")
# st.markdown("**this is bold**")
# st.markdown("# large heading")
# st.markdown("I am learning `Python`.")
# st.code("""
# name="Alex"
# print(name)
# """,language="Python")
# st.success("Operation completed!")
# st.warning("Be careful!")
# st.error("Something went wrong!")
# st.info("This is useful information.")
# # import streamlit as st
# # st.title("Button Example")
# # st.button("Click me")

# import streamlit as st
# st.title("My Application")
# if st.button("click me"):
#     st.write("you click me")

# if st.button("say hello"):
#     st.success("hello welcome to streamlit")

# import streamlit as st
# st.title("Counter Application")

# if "count" not in st.session_state:
#     st.session_state.count=0

# if st.button("Increase"):
#     st.session_state.count +=1

# if st.button("Decrease"):
#     st.session_state.count -=1

# st.write("Counter:",st.session_state.count)
import streamlit as st
st.title("My AI Assistant")

prompt=st.text_input("Ask me anythings")#single line text
if st.button("submit"):
    st.write("your prompt:",prompt)

text=st.text_area("Enter your text")#multi line text
if st.button("Analyze"):
    st.write("Text receive")
    st.write(text)

model=st.selectbox(
    "choose your AI model",
    ["GPT","Gemini","Llama"]
)
st.write("Selected model:",model)

st.title("ML Prediction App")

age=st.number_input(
    "Enter your age",
    min_value=1,
    max_value=100,
    value=25
)
st.write("Age:",age)
st.title("AI Settings")

temperature = st.slider(
    "Choose temperature",
    0.0,
    2.0,
    0.7
)

st.write("Temperature:", temperature)