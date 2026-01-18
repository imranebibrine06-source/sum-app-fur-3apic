import streamlit as st

st.set_page_config(page_title="sttoped Average", layout="centered")

st.title("📘 Average Calculator(if you are watrib or hshomi, go f yourself )")
st.caption("by imran, for imran(if you dont know english not my probleme)")

st.divider()

# 🔒 Hard-coded subjects (EDIT THESE NAMES)
subjects = [
    "Mathematics",
    "Physics",
    "SVT",
    "Arabic",
    "French",
    "English",
    "Islamic Education",
    "Social Studies",
    "Technology",
    "Sports"
]

TOTAL_SUBJECTS = 10
EXAMS_PER_SUBJECT = 4

final_sum = 0.0
final_count = 0

for subject in subjects:
    st.subheader(subject)

    exams = []
    cols = st.columns(EXAMS_PER_SUBJECT)

    for i in range(EXAMS_PER_SUBJECT):
        with cols[i]:
            value = st.text_input(
                f"Exam {i + 1}",
                placeholder="leave blank",
                key=f"{subject}_{i}"
            )

            if value.strip() != "":
                try:
                    grade = float(value)
                    if 0 <= grade <= 20:
                        exams.append(grade)
                    else:
                        st.warning("Grade must be between 0 and 20")
                except ValueError:
                    st.warning("Enter a valid number")

    # Calculate subject average ONLY if exams exist
    if len(exams) > 0:
        subject_avg = sum(exams) / len(exams)
        st.write(f"➡️ **Average:** `{subject_avg:.2f} / 20`")

        final_sum += subject_avg
        final_count += 1
    else:
        st.write("➡️ **No grades entered**")

    st.divider()

# 📊 Final Average
st.header("📊 Final Result")

if final_count > 0:
    final_average = final_sum / final_count
    st.metric("Final Average", f"{final_average:.2f} / 20")
else:
    st.warning("No grades entered for any subject.")
