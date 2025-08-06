import streamlit as st
from googletrans import Translator, LANGUAGES

# Title and description
st.title("🌐 Language Translator")
st.write("Translate text from one language to another using Google Translate API.")

# Initialize the translator
translator = Translator()

# List of language names (values of LANGUAGES dictionary)
language_names = list(LANGUAGES.values())

# Language selection
source_lang = st.selectbox("Select Source Language", language_names, index=language_names.index("english"))
target_lang = st.selectbox("Select Destination Language", language_names, index=language_names.index("hindi"))

# Text input
input_text = st.text_area("Enter text to translate")

# Translation function
def translate_text(text, src_lang, dest_lang):
    try:
        # Get the language codes from language names
        src_code = list(LANGUAGES.keys())[list(LANGUAGES.values()).index(src_lang.lower())]
        dest_code = list(LANGUAGES.keys())[list(LANGUAGES.values()).index(dest_lang.lower())]

        translation = translator.translate(text, src=src_code, dest=dest_code)
        return translation.text
    except Exception as e:
        return f"❌ Error: {str(e)}"

# Button and result
if st.button("Translate"):
    if input_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        result = translate_text(input_text, source_lang, target_lang)
        st.subheader("📝 Translated Text:")
        st.success(result)
