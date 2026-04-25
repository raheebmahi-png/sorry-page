import streamlit as st

# Setting up the page title
st.set_page_config(page_title="A Special Message", page_icon="❤️")

# The main content
st.title("For My Favorite Person ❤️")
st.header("I am truly sorry.")

st.write("""
I know I messed up, and I wanted to do something different to show you I care.
I built this little website just for you.
I hope it brings a smile to your face and shows you how much I care about you.
I really love you. This is all i can think of doing right now because I just learned coding.
I hope you forgive me and we can move forward together. 
I promise to do better and be better for you. You deserve the best, and I want to be that for you. Thank you for being patient with me and giving me a chance to make things right. I love you so much! ❤️
I know I've not been giving too much efforts. Ami ektu lazy. But I am sorry for that.
Ami chesta korbo r vul na korar. Ami chesta korbo aro valo premik hote.
""")
# The balloon surprise
if st.button("Click me?"):
	st.balloons()
	st.success("Thank you for even looking at this. I love you! ❤️")