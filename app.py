import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image
import string

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto three images to generate Note summary and quizzes")

st.divider()


with st.sidebar:

    # image
    st.header("Controls")
    images=st.file_uploader(
        "Upload the photos of your note",
        type=['jpg','jpeg','png','jfif'],
        accept_multiple_files=True
    )
    pil_images=[]
    for img in images:
        pil_image=Image.open(img)
        pil_images.append(pil_image)


    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded images")
            col=st.columns(len(images))

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty

    selected_option=st.selectbox(
        "Enter the difficulty of your quiz",
        ("Easy","Medium","Hard"),
        index=None,
    )

    pressed=st.button("Click the button to initiate AI",type="primary")

if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a difficulty")
    
    if images and selected_option:

        # note
        with st.container(border=True):
            st.subheader("Your Note")

            with st.spinner("AI is writing your note.."):
                generated_notes=note_generator(pil_images)
                st.markdown(generated_notes)

        # Audio Transcript
        with st.container(border=True):
            st.subheader("Audio Transcription")

            with st.spinner("AI generating your audio transcription..."):

                generated_notes=generated_notes.replace("#","")
                generated_notes=generated_notes.replace("*","")
                generated_notes=generated_notes.replace("_","")
                generated_notes=generated_notes.replace("`","")
                audio_transcript=audio_transcription(generated_notes)
                st.audio(audio_transcript)

        # quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) Difficulty")
            

            with st.spinner("AI generating your Quizzes..."):
                quizzes=quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)