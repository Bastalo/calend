import streamlit as st
import json
import os
from datetime import date

NOTES_FILE = "calendar_notes.json"

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_notes(notes):
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)

st.set_page_config(page_title="Мой Календарь", page_icon="📅")
st.title("📅 Личный календарь заметок")

notes = load_notes()

st.sidebar.header("Навигация")
selected_date = st.sidebar.date_input("Выберите дату", date.today())
date_str = str(selected_date)

st.subheader(f"Заметки на {selected_date.strftime('%d.%m.%Y')}")

current_note = notes.get(date_str, "")

with st.form(key="note_form"):
    new_note = st.text_area("Ваши планы/мысли:", value=current_note, height=200)
    submit_button = st.form_submit_button(label="Сохранить заметку")

if submit_button:
    if new_note.strip(): 
        notes[date_str] = new_note
        st.success("✅ Заметка сохранена!")
    else:
        if date_str in notes:
            del notes[date_str]
            st.warning("🗑 Заметка удалена")
    
    save_notes(notes)

st.markdown("---")
st.subheader("📅 Дни с заметками")
if notes:
    for d, text in sorted(notes.items(), reverse=True):
        with st.expander(f"{d} — {text[:30]}..."):
            st.write(text)
else:
    st.info("Пока нет заметок.")
