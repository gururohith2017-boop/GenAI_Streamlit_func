import streamlit as st
st.title("Streamlit API Concepts")
st.header("1. Displaying Text")
st.write("Streamlit allows you to display text in various formats, including plain text, markdown, and LaTeX. You can use the `st.write()` function to display text in your app.")
st.subheader("Example:value")
st.write("Hello, Streamlit!")
st.markdown("This is **bold** text and this is *italic* text.")
st.latex(r"e^{i\pi} + 1 = 0")   


#text input
st.header("2. Text Input")
st.write("You can use the `st.text_input()` function to create a text input box where users can enter text. The function returns the input value as a string.")
user_input = st.text_input("Enter your name:")      
st.write(f"Hello, {user_input}!")       

#text age
st.header("3. Number Input")
st.write("You can use the `st.number_input()` function to create a number input box where users can enter a numeric value. The function returns the input value as a float.")
user_age = st.number_input("Enter your age:", min_value=0, max_value=150, step=1)
st.write(f"You are {user_age} years old.")

#button
st.header("4. Button")
st.write("You can use the `st.button()` function to create a button that users can click. The function returns `True` if the button is clicked, and `False` otherwise.")
if st.button("Click me!"):
    st.write("Button clicked!") 

    #slider
st.header("5. Slider")
st.write("You can use the `st.slider()` function to create a slider that allows users to select a value from a range. The function returns the selected value.")
slider_value = st.slider("Select a value:", min_value=0, max_value=100, step=1)
st.write(f"You selected: {slider_value}")       

#dropdown
st.header("6. Dropdown")
st.write("You can use the `st.selectbox()` function to create a dropdown menu that allows users to select an option from a list. The function returns the selected option.")
city = ["New York", "Los Angeles", "Chicago"]
selected_option = st.selectbox("Choose a city:", city)
st.write(f"You selected: {selected_option}")    

#checkbox
st.header("7. Checkbox")
st.write("You can use the `st.checkbox()` function to create a checkbox that users can check or uncheck. The function returns `True` if the checkbox is checked, and `False` otherwise.")
if st.checkbox("I agree to the terms and conditions!"):
    st.write("Thank you for agreeing!")

    #showing message
st.header("8. Displaying Messages")
st.write("You can use the `st.success()`, `st.info()`, `st.warning()`, and `st.error()` functions to display different types of messages in your app.")
st.success("This is a success message!")
st.info("This is an info message!")
st.warning("This is a warning message!")
st.error("This is an error message!")   
