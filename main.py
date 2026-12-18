import streamlit as st
import random
import os
import tempfile

from music21 import stream, note, tempo, instrument

st.set_page_config(
    page_title="AI Music Composer",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Generative AI Music Composition")
st.subheader("Create your own music with AI-inspired composition")

st.write("Choose your music preferences and generate a MIDI melody.")

style = st.selectbox(
    "Select Music Style",
    ["Classical", "Happy", "Sad", "Relaxing"]
)

duration = st.slider(
    "Number of Notes",
    min_value=8,
    max_value=64,
    value=16
)

if st.button("🎶 Generate Music"):

    melody = stream.Stream()
    melody.append(instrument.Piano())
    melody.append(tempo.MetronomeMark(number=100))

    scales = {
        "Classical": [60, 62, 64, 65, 67, 69, 71],
        "Happy": [60, 62, 64, 67, 69],
        "Sad": [60, 62, 63, 65, 67],
        "Relaxing": [60, 64, 65, 67, 69]
    }

    for i in range(duration):
        pitch = random.choice(scales[style])
        melody.append(note.Note(pitch, quarterLength=1))

    temp_file = tempfile.NamedTemporaryFile(
        suffix=".mid", delete=False
    )
    temp_file.close()

    melody.write("midi", fp=temp_file.name)

    with open(temp_file.name, "rb") as file:
        midi_data = file.read()

    os.unlink(temp_file.name)

    st.success("Your music has been generated!")

    st.download_button(
        "⬇️ Download Your Music",
        data=midi_data,
        file_name="my_generated_music.mid",
        mime="audio/midi"
    )