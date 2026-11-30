import tkinter as tk
from tkinter import messagebox

# -------------------- QUESTIONS (40 QUESTIONS) --------------------
questions = [
    # Extraversion (E) vs Introversion (I)
    {"question": "At a social event, you usually:", "a": ("Meet and talk to new people", "E"), "b": ("Spend time with a few familiar people", "I")},
    {"question": "After a busy day, you prefer to:", "a": ("Go out and socialize", "E"), "b": ("Relax quietly on your own", "I")},
    {"question": "When working in a group, you:", "a": ("Think aloud and share ideas", "E"), "b": ("Think privately before sharing", "I")},
    {"question": "You feel more comfortable when you:", "a": ("Are actively involved in activities", "E"), "b": ("Have time for independent activities", "I")},
    {"question": "When meeting someone new, you:", "a": ("Usually start the conversation", "E"), "b": ("Wait until a conversation develops", "I")},
    {"question": "Your ideal study environment is:", "a": ("A lively group setting", "E"), "b": ("A quiet individual space", "I")},
    {"question": "When sharing an idea, you prefer to:", "a": ("Discuss it with others immediately", "E"), "b": ("Develop it privately first", "I")},
    {"question": "In your free time, you often:", "a": ("Enjoy activities with others", "E"), "b": ("Enjoy personal hobbies", "I")},
    {"question": "You are usually:", "a": ("Open and expressive", "E"), "b": ("Reserved and reflective", "I")},
    {"question": "When solving a problem, you prefer:", "a": ("Brainstorming with people", "E"), "b": ("Working it out independently", "I")},

    # Sensing (S) vs Intuition (N)
    {"question": "You are more interested in:", "a": ("Practical facts and details", "S"), "b": ("Patterns and possibilities", "N")},
    {"question": "When learning something new, you prefer:", "a": ("Clear examples and instructions", "S"), "b": ("Big-picture concepts and theories", "N")},
    {"question": "You usually notice:", "a": ("Specific details around you", "S"), "b": ("Connections between different ideas", "N")},
    {"question": "You trust information that is:", "a": ("Based on experience and evidence", "S"), "b": ("Based on possibilities and insights", "N")},
    {"question": "When explaining something, you use:", "a": ("Real examples", "S"), "b": ("Analogies and possibilities", "N")},
    {"question": "You are more drawn to:", "a": ("What is happening now", "S"), "b": ("What could happen in the future", "N")},
    {"question": "You prefer instructions that are:", "a": ("Specific and step-by-step", "S"), "b": ("Flexible and open-ended", "N")},
    {"question": "When reading, you enjoy:", "a": ("Realistic stories and information", "S"), "b": ("Symbolism and imaginative ideas", "N")},
    {"question": "You tend to focus on:", "a": ("What is directly observable", "S"), "b": ("What something might mean", "N")},
    {"question": "You describe yourself as more:", "a": ("Practical and realistic", "S"), "b": ("Imaginative and future-focused", "N")},

    # Thinking (T) vs Feeling (F)
    {"question": "When making an important decision, you prioritize:", "a": ("Logic and consistency", "T"), "b": ("Values and people's feelings", "F")},
    {"question": "When giving feedback, you prefer to be:", "a": ("Direct and objective", "T"), "b": ("Gentle and considerate", "F")},
    {"question": "During a disagreement, you focus on:", "a": ("Finding the most logical answer", "T"), "b": ("Understanding everyone's perspective", "F")},
    {"question": "You admire people who are:", "a": ("Fair and analytical", "T"), "b": ("Compassionate and supportive", "F")},
    {"question": "When someone asks for advice, you usually:", "a": ("Suggest practical solutions", "T"), "b": ("Offer emotional support first", "F")},
    {"question": "You believe a good decision should be:", "a": ("Rational and consistent", "T"), "b": ("Considerate of human impact", "F")},
    {"question": "When evaluating an argument, you look for:", "a": ("Evidence and logical reasoning", "T"), "b": ("Values and personal context", "F")},
    {"question": "In teamwork, you value:", "a": ("Competence and clear results", "T"), "b": ("Cooperation and harmony", "F")},
    {"question": "When resolving conflict, you prefer:", "a": ("Addressing the facts directly", "T"), "b": ("Finding an understanding between people", "F")},
    {"question": "You are more likely to describe yourself as:", "a": ("Analytical and objective", "T"), "b": ("Empathetic and considerate", "F")},

    # Judging (J) vs Perceiving (P)
    {"question": "When planning a project, you prefer:", "a": ("A clear schedule", "J"), "b": ("Room for changes", "P")},
    {"question": "Your workspace is usually:", "a": ("Organized and structured", "J"), "b": ("Flexible and adaptable", "P")},
    {"question": "When completing tasks, you prefer to:", "a": ("Finish them ahead of time", "J"), "b": ("Keep options open until needed", "P")},
    {"question": "When making plans with friends, you like to:", "a": ("Decide the details in advance", "J"), "b": ("Decide spontaneously", "P")},
    {"question": "You feel more comfortable with:", "a": ("Predictable routines", "J"), "b": ("Variety and flexibility", "P")},
    {"question": "When facing a deadline, you usually:", "a": ("Work with a planned schedule", "J"), "b": ("Adapt your approach as you go", "P")},
    {"question": "You prefer holidays that are:", "a": ("Planned and organized", "J"), "b": ("Open to unexpected experiences", "P")},
    {"question": "When making decisions, you prefer to:", "a": ("Reach a conclusion quickly", "J"), "b": ("Explore several possibilities", "P")},
    {"question": "You approach daily tasks by:", "a": ("Following a to-do list", "J"), "b": ("Choosing based on the situation", "P")},
    {"question": "You prefer your lifestyle to be:", "a": ("Structured and planned", "J"), "b": ("Spontaneous and flexible", "P")}
]



# -------------------- PERSONALITY DATA (ALL 16 TYPES) --------------------
personality_data = {
    "INTJ": {
        "desc": "The Architect - Strategic, independent, and analytical.",
        "story": "You enjoy understanding complex systems and developing long-term plans. You often look for ways to improve ideas and solve difficult problems.",
        "strengths": "Strategic thinking, independence, curiosity, and problem-solving.",
        "challenges": "You may sometimes overanalyze situations or find it difficult to express emotions.",
        "communication": "Direct, thoughtful, and focused on ideas.",
        "work": "You may enjoy independent projects, research, planning, and solving complex problems.",
        "career": "Scientist, Engineer, Software Developer, Researcher, Architect"
    },
    "INTP": {
        "desc": "The Logician - Curious, inventive, and analytical.",
        "story": "You enjoy exploring theories, asking questions, and understanding how things work. You often find interesting connections between ideas.",
        "strengths": "Creativity, logical reasoning, curiosity, and originality.",
        "challenges": "You may sometimes overthink decisions or delay completing routine tasks.",
        "communication": "Analytical, exploratory, and idea-focused.",
        "work": "You may enjoy research, experimentation, independent learning, and complex challenges.",
        "career": "Researcher, Programmer, Scientist, Mathematician, Analyst"
    },
    "ENTJ": {
        "desc": "The Commander - Decisive, organized, and ambitious.",
        "story": "You enjoy setting goals, organizing people, and turning ambitious ideas into action. You often look for efficient ways to achieve results.",
        "strengths": "Leadership, organization, confidence, and strategic planning.",
        "challenges": "You may sometimes become impatient or overlook other people's perspectives.",
        "communication": "Confident, direct, and goal-oriented.",
        "work": "You may enjoy leadership roles, project planning, and coordinating teams.",
        "career": "Manager, Entrepreneur, Consultant, Executive, Project Leader"
    },
    "ENTP": {
        "desc": "The Debater - Innovative, energetic, and curious.",
        "story": "You enjoy exploring possibilities, challenging assumptions, and discussing new ideas. You often find excitement in solving unusual problems.",
        "strengths": "Innovation, adaptability, communication, and quick thinking.",
        "challenges": "You may sometimes lose interest in repetitive tasks or leave projects unfinished.",
        "communication": "Expressive, persuasive, and intellectually curious.",
        "work": "You may enjoy brainstorming, creative problem-solving, and exploring new projects.",
        "career": "Entrepreneur, Designer, Consultant, Journalist, Inventor"
    },
    "INFJ": {
        "desc": "The Advocate - Insightful, thoughtful, and idealistic.",
        "story": "You often look for deeper meaning in experiences and care about helping people grow. You enjoy connecting ideas with personal values.",
        "strengths": "Empathy, insight, creativity, and dedication.",
        "challenges": "You may sometimes take on too much responsibility or expect too much from yourself.",
        "communication": "Thoughtful, considerate, and meaningful.",
        "work": "You may enjoy purposeful projects, mentoring, research, and creative work.",
        "career": "Counselor, Writer, Teacher, Researcher, Designer"
    },
    "INFP": {
        "desc": "The Mediator - Imaginative, empathetic, and idealistic.",
        "story": "You are often guided by personal values and imagination. You enjoy creative expression and finding meaning in everyday experiences.",
        "strengths": "Creativity, empathy, open-mindedness, and authenticity.",
        "challenges": "You may sometimes avoid difficult conversations or struggle with practical deadlines.",
        "communication": "Gentle, expressive, and values-focused.",
        "work": "You may enjoy creative projects, independent work, and meaningful collaboration.",
        "career": "Writer, Artist, Designer, Teacher, Researcher"
    },
    "ENFJ": {
        "desc": "The Protagonist - Supportive, inspiring, and organized.",
        "story": "You enjoy encouraging people and helping groups work toward shared goals. You often notice opportunities for people to learn and grow.",
        "strengths": "Communication, empathy, organization, and encouragement.",
        "challenges": "You may sometimes prioritize other people's needs over your own.",
        "communication": "Warm, expressive, and encouraging.",
        "work": "You may enjoy teamwork, mentoring, teaching, and organizing group projects.",
        "career": "Teacher, Trainer, Manager, Counselor, Human Resources Professional"
    },
    "ENFP": {
        "desc": "The Campaigner - Enthusiastic, creative, and curious.",
        "story": "You enjoy exploring new experiences, connecting with people, and discovering possibilities. Your imagination often leads you toward fresh ideas.",
        "strengths": "Creativity, enthusiasm, communication, and adaptability.",
        "challenges": "You may sometimes struggle with routine or maintaining focus on long projects.",
        "communication": "Expressive, friendly, and enthusiastic.",
        "work": "You may enjoy creative collaboration, communication, and developing new ideas.",
        "career": "Teacher, Marketer, Journalist, Designer, Entrepreneur"
    },
    "ISTJ": {
        "desc": "The Logistician - Responsible, practical, and dependable.",
        "story": "You appreciate clear expectations and reliable methods. You often approach responsibilities carefully and value consistency.",
        "strengths": "Reliability, attention to detail, discipline, and organization.",
        "challenges": "You may sometimes find unexpected changes uncomfortable.",
        "communication": "Clear, factual, and straightforward.",
        "work": "You may enjoy structured tasks, careful planning, and practical problem-solving.",
        "career": "Accountant, Laboratory Technician, Administrator, Engineer, Quality Analyst"
    },
    "ISFJ": {
        "desc": "The Defender - Considerate, dependable, and observant.",
        "story": "You often notice what others need and appreciate creating a supportive environment. You value responsibility and meaningful relationships.",
        "strengths": "Patience, reliability, observation, and consideration.",
        "challenges": "You may sometimes find it difficult to say no or adapt to sudden changes.",
        "communication": "Respectful, attentive, and supportive.",
        "work": "You may enjoy organized environments, practical service, and cooperative projects.",
        "career": "Healthcare Professional, Teacher, Administrator, Research Assistant, Librarian"
    },
    "ESTJ": {
        "desc": "The Executive - Organized, practical, and decisive.",
        "story": "You appreciate clear systems, defined responsibilities, and achievable goals. You often enjoy bringing structure to group activities.",
        "strengths": "Organization, responsibility, decision-making, and leadership.",
        "challenges": "You may sometimes become too focused on rules or established methods.",
        "communication": "Direct, organized, and practical.",
        "work": "You may enjoy managing projects, coordinating teams, and improving processes.",
        "career": "Operations Manager, Administrator, Project Manager, Business Owner, Supervisor"
    },
    "ESFJ": {
        "desc": "The Consul - Sociable, supportive, and responsible.",
        "story": "You enjoy building connections and helping create a cooperative environment. You often value shared responsibilities and community.",
        "strengths": "Teamwork, organization, empathy, and communication.",
        "challenges": "You may sometimes worry too much about approval or disagreement.",
        "communication": "Friendly, expressive, and considerate.",
        "work": "You may enjoy collaborative environments and roles involving people and coordination.",
        "career": "Teacher, Event Coordinator, Human Resources Professional, Healthcare Worker, Administrator"
    },
    "ISTP": {
        "desc": "The Virtuoso - Practical, observant, and adaptable.",
        "story": "You enjoy understanding how things function and learning through hands-on experience. You often prefer practical solutions to complicated problems.",
        "strengths": "Adaptability, observation, technical thinking, and practical skills.",
        "challenges": "You may sometimes lose interest in long-term planning or explaining your thoughts.",
        "communication": "Concise, calm, and practical.",
        "work": "You may enjoy technical tasks, experiments, troubleshooting, and hands-on projects.",
        "career": "Engineer, Technician, Laboratory Specialist, Mechanic, Programmer"
    },
    "ISFP": {
        "desc": "The Adventurer - Artistic, observant, and flexible.",
        "story": "You often appreciate creativity, personal expression, and experiences that connect with your values. You enjoy exploring ideas through practical creativity.",
        "strengths": "Creativity, sensitivity, flexibility, and observation.",
        "challenges": "You may sometimes avoid conflict or find strict routines limiting.",
        "communication": "Gentle, personal, and expressive.",
        "work": "You may enjoy creative tasks, hands-on projects, and flexible environments.",
        "career": "Artist, Designer, Photographer, Craftsperson, Environmental Specialist"
    },
    "ESTP": {
        "desc": "The Entrepreneur - Energetic, observant, and action-oriented.",
        "story": "You enjoy engaging with the world around you and responding to practical challenges. You often learn by trying things and gaining experience.",
        "strengths": "Adaptability, confidence, observation, and problem-solving.",
        "challenges": "You may sometimes act before considering long-term consequences.",
        "communication": "Engaging, direct, and energetic.",
        "work": "You may enjoy active environments, practical challenges, and fast-moving projects.",
        "career": "Entrepreneur, Sales Professional, Event Coordinator, Emergency Services Professional, Business Developer"
    },
    "ESFP": {
        "desc": "The Entertainer - Expressive, friendly, and spontaneous.",
        "story": "You enjoy sharing experiences, connecting with people, and bringing energy to activities. You often appreciate learning through direct involvement.",
        "strengths": "Friendliness, adaptability, enthusiasm, and communication.",
        "challenges": "You may sometimes find long-term planning or repetitive tasks less engaging.",
        "communication": "Expressive, approachable, and enthusiastic.",
        "work": "You may enjoy interactive environments, creative activities, and collaborative projects.",
        "career": "Performer, Event Planner, Teacher, Designer, Hospitality Professional"
    }
}

# -------------------- TRAIT DATA --------------------
trait_labels = {
    "E": "Extraversion",
    "I": "Introversion",
    "S": "Sensing",
    "N": "Intuition",
    "T": "Thinking",
    "F": "Feeling",
    "J": "Judging",
    "P": "Perceiving"
}

# -------------------- GLOBAL VARIABLES --------------------
scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
current_question = 0
answer_history = []
history_db = []

# -------------------- GUI --------------------
root = tk.Tk()
root.title("MBTI Personality Test (Advanced)")
root.geometry("800x600")

# -------------------- WELCOME --------------------
welcome = tk.Frame(root)

tk.Label(welcome, text="MBTI Personality Test", font=("Arial", 24, "bold")).pack(pady=20)
tk.Label(welcome, text="Enter your name:", font=("Arial", 12)).pack()

name_entry = tk.Entry(welcome, font=("Arial", 12))
name_entry.pack(pady=10)

# -------------------- QUIZ --------------------
quiz = tk.Frame(root)

progress = tk.Label(quiz, font=("Arial", 12, "bold"))
progress.pack(pady=10)

question_lbl = tk.Label(quiz, font=("Arial", 14), wraplength=700)
question_lbl.pack(pady=20)

answer = tk.StringVar()

opt1 = tk.Radiobutton(quiz, variable=answer, value="a", font=("Arial", 12))
opt1.pack(anchor="w", padx=100)

opt2 = tk.Radiobutton(quiz, variable=answer, value="b", font=("Arial", 12))
opt2.pack(anchor="w", padx=100)

# -------------------- FUNCTIONS --------------------
def reset_test():
    global scores, current_question, answer_history
    scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
    current_question = 0
    answer_history = []

def show_question():
    global current_question

    q = questions[current_question]

    progress.config(text=f"Question {current_question+1}/{len(questions)}")
    question_lbl.config(text=q["question"])
    opt1.config(text=q["a"][0])
    opt2.config(text=q["b"][0])

    if current_question < len(answer_history):
        answer.set(answer_history[current_question])
    else:
        answer.set("")
    back_button.config(state="normal" if current_question > 0 else "disabled")
    
        
        
def draw_trait_chart(parent):
    frame = tk.LabelFrame(parent, text="Personality Trait Comparison", padx=10, pady=10)
    frame.pack(fill="both", padx=10, pady=10)

    traits = [("E","I"), ("S","N"), ("T","F"), ("J","P")]

    for a, b in traits:
        a_val = scores[a]
        b_val = scores[b]

        tk.Label(frame, text=f"{trait_labels[a]} vs {trait_labels[b]}").pack()

        bar = tk.Canvas(frame, height=20, width=400)
        bar.pack(pady=5)

        total = a_val + b_val if (a_val + b_val) != 0 else 1
        a_width = (a_val / total) * 400

        bar.create_rectangle(0, 0, a_width, 20, fill="blue")
        bar.create_rectangle(a_width, 0, 400, 20, fill="red")


def show_result():
    mbti = ""
    mbti += "E" if scores["E"] >= scores["I"] else "I"
    mbti += "S" if scores["S"] >= scores["N"] else "N"
    mbti += "T" if scores["T"] >= scores["F"] else "F"
    mbti += "J" if scores["J"] >= scores["P"] else "P"

    data = personality_data.get(mbti, {
        "desc": "Unique personality type.",
        "story": "Your personality is complex and unique.",
        "strengths": "Many different strengths.",
        "challenges": "Different areas for growth.",
        "communication": "Your communication style is individual.",
        "work": "Different work environments may suit you.",
        "career": "Multiple career interests."
    })

    history_db.append({
        "type": mbti,
        "scores": scores.copy(),
        "name": name_entry.get(),
        "data": data
    })

    win = tk.Toplevel(root)
    win.title("Your Personality Result")
    win.geometry("800x750")

    # Scrollable result area
    container = tk.Frame(win)
    container.pack(fill="both", expand=True)

    result_canvas = tk.Canvas(container)
    scrollbar = tk.Scrollbar(
        container,
        orient="vertical",
        command=result_canvas.yview
    )

    result_canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    result_canvas.pack(side="left", fill="both", expand=True)

    result_frame = tk.Frame(result_canvas, padx=25, pady=15)

    result_canvas.create_window(
        (0, 0),
        window=result_frame,
        anchor="nw"
    )

    result_frame.bind(
        "<Configure>",
        lambda event: result_canvas.configure(
            scrollregion=result_canvas.bbox("all")
        )
    )

    # Personality result
    tk.Label(
        result_frame,
        text=f"Your Personality Type: {mbti}",
        font=("Arial", 22, "bold")
    ).pack(pady=15)

    tk.Label(
        result_frame,
        text=data["desc"],
        font=("Arial", 13),
        wraplength=700
    ).pack(pady=10)

    # Profile sections
    sections = [
        ("Your Personality Story", "story"),
        ("Your Strengths", "strengths"),
        ("Your Challenges", "challenges"),
        ("Communication Style", "communication"),
        ("Work Preferences", "work"),
        ("Career Interests", "career")
    ]

    for heading, key in sections:
        tk.Label(
            result_frame,
            text=heading,
            font=("Arial", 14, "bold")
        ).pack(anchor="w", pady=(15, 5))

        tk.Label(
            result_frame,
            text=data.get(key, "Information unavailable."),
            font=("Arial", 11),
            wraplength=700,
            justify="left",
            anchor="w"
        ).pack(anchor="w", fill="x")

    # Trait chart
    tk.Label(
        result_frame,
        text="Your Personality Trait Scores",
        font=("Arial", 14, "bold")
    ).pack(pady=(20, 5))

    draw_trait_chart(result_frame)

    # Disclaimer
    tk.Label(
        result_frame,
        text="Note: MBTI results are a general personality framework, "
            "not a scientific diagnosis or a fixed definition of who you are.",
        font=("Arial", 9, "italic"),
        wraplength=700
    ).pack(pady=20)

    # Restart button stays visible at the bottom
    tk.Button(
        win,
        text="Finish & Restart",
        command=lambda: restart_app(win)
    ).pack(pady=10)



def restart_app(result_window):

    result_window.destroy()

    reset_test()

    quiz.pack_forget()

    name_entry.delete(0, tk.END)

    welcome.pack(fill="both", expand=True)
    
    
def show_history():
    hist = tk.Toplevel(root)
    hist.title("History")
    hist.geometry("500x400")

    tk.Label(hist, text="Saved Results", font=("Arial", 16, "bold")).pack()

    for i, item in enumerate(history_db):
        tk.Label(hist, text=f"{i+1}. {item['name']} - {item['type']}").pack(anchor="w")

def back_q():
    global current_question

    if current_question > 0:
        current_question -= 1
        show_question()
        

def next_q():
    global current_question

    if answer.get() == "":
        messagebox.showwarning("Warning", "Select an answer")
        return

    selected_answer = answer.get()
    letter = questions[current_question][selected_answer][1]

    if current_question < len(answer_history):
        old_answer = answer_history[current_question]
        old_letter = questions[current_question][old_answer][1]
        scores[old_letter] -= 1
        answer_history[current_question] = selected_answer
    else:
        answer_history.append(selected_answer)

    scores[letter] += 1
    current_question += 1

    if current_question < len(questions):
        show_question()
    else:
        show_result()
        

def start():
    if name_entry.get() == "":
        messagebox.showwarning("Warning", "Enter name")
        return

    welcome.pack_forget()
    quiz.pack(fill="both", expand=True)
    show_question()

# -------------------- BUTTONS --------------------
tk.Button(welcome, text="Start Test", command=start, bg="lightgreen", width=20).pack(pady=20)
tk.Button(welcome, text="View History", command=show_history, bg="orange", width=20).pack(pady=10)
back_button = tk.Button(quiz, text="Back", command=back_q, bg="lightyellow", width=20, state="disabled")
back_button.pack(pady=5)
tk.Button(quiz, text="Next", command=next_q, bg="lightblue", width=20).pack(pady=20)

# -------------------- RUN --------------------
welcome.pack(fill="both", expand=True)
root.mainloop()

