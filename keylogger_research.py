import tkinter as tk
from tkinter import messagebox
from datetime import datetime


# ============================================================
# KEYLOGGER SECURITY RESEARCH
# STEP 11 - POLISHED VERSION
# ============================================================

keystroke_count = 0
letter_count = 0
number_count = 0
special_count = 0
space_count = 0
backspace_count = 0

start_time = None
monitoring = False


# ============================================================
# START MONITORING
# ============================================================

def start_monitoring():

    global monitoring

    monitoring = True

    monitoring_status.config(
        text="MONITORING: ACTIVE"
    )

    status.config(
        text="Monitoring started. Type test data below."
    )


# ============================================================
# STOP MONITORING
# ============================================================

def stop_monitoring():

    global monitoring

    monitoring = False

    monitoring_status.config(
        text="MONITORING: STOPPED"
    )

    status.config(
        text="Monitoring stopped."
    )


# ============================================================
# KEY PRESSED
# ============================================================

def key_pressed(event):

    global keystroke_count
    global letter_count
    global number_count
    global special_count
    global space_count
    global backspace_count
    global start_time

    # Only process keys when monitoring is active

    if not monitoring:
        return

    # Start timer with first key

    if keystroke_count == 0:

        start_time = datetime.now()

    keystroke_count += 1

    key_name = event.keysym

    # --------------------------------------------------------
    # CLASSIFY KEY
    # --------------------------------------------------------

    if key_name == "space":

        space_count += 1

    elif key_name == "BackSpace":

        backspace_count += 1

    elif event.char.isalpha():

        letter_count += 1

    elif event.char.isdigit():

        number_count += 1

    elif event.char:

        special_count += 1

    # --------------------------------------------------------
    # TIME
    # --------------------------------------------------------

    current_time = datetime.now()

    timestamp = current_time.strftime(
        "%H:%M:%S"
    )

    # --------------------------------------------------------
    # UPDATE DISPLAY
    # --------------------------------------------------------

    last_key_label.config(
        text="Last key event: " + key_name
    )

    counter_label.config(
        text=str(keystroke_count)
    )

    time_label.config(
        text=timestamp
    )

    letters_label.config(
        text=str(letter_count)
    )

    numbers_label.config(
        text=str(number_count)
    )

    special_label.config(
        text=str(special_count)
    )

    spaces_label.config(
        text=str(space_count)
    )

    backspace_label.config(
        text=str(backspace_count)
    )

    # --------------------------------------------------------
    # TYPING SPEED
    # --------------------------------------------------------

    elapsed_seconds = (
        current_time - start_time
    ).total_seconds()

    if elapsed_seconds > 0:

        kpm = (
            keystroke_count
            / elapsed_seconds
        ) * 60

        speed_label.config(
            text=str(round(kpm, 1)) + " KPM"
        )

        elapsed_label.config(
            text=str(round(elapsed_seconds, 1))
            + " sec"
        )


# ============================================================
# GENERATE SECURITY REPORT
# ============================================================

def generate_report():

    if keystroke_count == 0:

        report_text.delete(
            "1.0",
            tk.END
        )

        report_text.insert(
            tk.END,
            "No monitored typing activity detected.\n\n"
            "Start monitoring and enter test data first."
        )

        return

    if start_time is not None:

        elapsed = (
            datetime.now() - start_time
        ).total_seconds()

    else:

        elapsed = 0

    if elapsed > 0:

        kpm = (
            keystroke_count
            / elapsed
        ) * 60

    else:

        kpm = 0

    backspace_ratio = (
        backspace_count
        / keystroke_count
    ) * 100

    # --------------------------------------------------------
    # OBSERVATIONS
    # --------------------------------------------------------

    observations = []

    if kpm > 300:

        observations.append(
            "High typing speed detected."
        )

    elif kpm < 80:

        observations.append(
            "Relatively slow typing detected."
        )

    else:

        observations.append(
            "Typing speed is within the test range."
        )

    if backspace_ratio > 15:

        observations.append(
            "Frequent backspace usage detected."
        )

    else:

        observations.append(
            "Backspace usage was relatively low."
        )

    if number_count > 0:

        observations.append(
            "Numeric input was detected."
        )

    if special_count > 0:

        observations.append(
            "Special-character input was detected."
        )

    # --------------------------------------------------------
    # CREATE REPORT
    # --------------------------------------------------------

    report_text.delete(
        "1.0",
        tk.END
    )

    report_text.insert(
        tk.END,
        "============================================\n"
    )

    report_text.insert(
        tk.END,
        "       KEYSTROKE SECURITY RESEARCH\n"
    )

    report_text.insert(
        tk.END,
        "              ANALYSIS REPORT\n"
    )

    report_text.insert(
        tk.END,
        "============================================\n\n"
    )

    report_text.insert(
        tk.END,
        "Total keystrokes : "
        + str(keystroke_count)
        + "\n"
    )

    report_text.insert(
        tk.END,
        "Elapsed time     : "
        + str(round(elapsed, 2))
        + " seconds\n"
    )

    report_text.insert(
        tk.END,
        "Typing speed     : "
        + str(round(kpm, 1))
        + " KPM\n\n"
    )

    report_text.insert(
        tk.END,
        "CHARACTER STATISTICS\n"
    )

    report_text.insert(
        tk.END,
        "--------------------\n"
    )

    report_text.insert(
        tk.END,
        "Letters          : "
        + str(letter_count)
        + "\n"
    )

    report_text.insert(
        tk.END,
        "Numbers          : "
        + str(number_count)
        + "\n"
    )

    report_text.insert(
        tk.END,
        "Special chars    : "
        + str(special_count)
        + "\n"
    )

    report_text.insert(
        tk.END,
        "Spaces           : "
        + str(space_count)
        + "\n"
    )

    report_text.insert(
        tk.END,
        "Backspaces       : "
        + str(backspace_count)
        + "\n\n"
    )

    report_text.insert(
        tk.END,
        "SECURITY OBSERVATIONS\n"
    )

    report_text.insert(
        tk.END,
        "---------------------\n"
    )

    for observation in observations:

        report_text.insert(
            tk.END,
            "• " + observation + "\n"
        )

    report_text.insert(
        tk.END,
        "\nPRIVACY\n"
    )

    report_text.insert(
        tk.END,
        "-------\n"
    )

    report_text.insert(
        tk.END,
        "This is a controlled security-research demo.\n"
    )

    report_text.insert(
        tk.END,
        "Monitoring is limited to this application.\n"
    )

    report_text.insert(
        tk.END,
        "No network transmission is performed.\n"
    )

    report_text.insert(
        tk.END,
        "Use dummy/test data only."
    )


# ============================================================
# CLEAR INPUT
# ============================================================

def clear_input():

    text_area.delete(
        "1.0",
        tk.END
    )

    status.config(
        text="Test input cleared."
    )


# ============================================================
# CLEAR STATISTICS
# ============================================================

def clear_statistics():

    global keystroke_count
    global letter_count
    global number_count
    global special_count
    global space_count
    global backspace_count
    global start_time

    keystroke_count = 0
    letter_count = 0
    number_count = 0
    special_count = 0
    space_count = 0
    backspace_count = 0

    start_time = None

    counter_label.config(text="0")
    time_label.config(text="--:--:--")
    elapsed_label.config(text="0 sec")
    speed_label.config(text="0 KPM")

    letters_label.config(text="0")
    numbers_label.config(text="0")
    special_label.config(text="0")
    spaces_label.config(text="0")
    backspace_label.config(text="0")

    last_key_label.config(
        text="Last key event: None"
    )

    report_text.delete(
        "1.0",
        tk.END
    )

    status.config(
        text="Statistics cleared."
    )


# ============================================================
# CLEAR EVERYTHING
# ============================================================

def clear_everything():

    global monitoring

    monitoring = False

    monitoring_status.config(
        text="MONITORING: STOPPED"
    )

    clear_input()
    clear_statistics()

    status.config(
        text="All local test data cleared."
    )


# ============================================================
# SHOW PRIVACY INFORMATION
# ============================================================

def show_privacy():

    messagebox.showinfo(
        "Privacy Information",
        "KEYLOGGER SECURITY RESEARCH\n\n"
        "This application is a controlled "
        "security-research demonstration.\n\n"
        "• Monitoring is limited to this application.\n"
        "• Monitoring requires the user to start it.\n"
        "• No system-wide key capture is performed.\n"
        "• No network transmission is performed.\n"
        "• Use dummy/test information only.\n"
    )


# ============================================================
# MAIN WINDOW
# ============================================================

def main():

    global monitoring_status
    global status
    global last_key_label
    global counter_label
    global time_label
    global elapsed_label
    global speed_label

    global letters_label
    global numbers_label
    global special_label
    global spaces_label
    global backspace_label

    global text_area
    global report_text

    window = tk.Tk()

    window.title(
        "Keylogger Security Research"
    )

    window.geometry(
        "900x900"
    )

    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        window
    )

    header.pack(
        fill="x",
        padx=20,
        pady=15
    )

    title = tk.Label(
        header,
        text="KEYLOGGER SECURITY RESEARCH",
        font=("Arial", 22, "bold")
    )

    title.pack()

    subtitle = tk.Label(
        header,
        text="Controlled Keystroke Analysis Demonstration",
        font=("Arial", 11)
    )

    subtitle.pack(
        pady=5
    )

    # ========================================================
    # PRIVACY NOTICE
    # ========================================================

    privacy_notice = tk.Label(
        window,
        text=(
            "⚠ PRIVACY: This application monitors only its "
            "own test area. Use dummy data."
        ),
        font=("Arial", 10)
    )

    privacy_notice.pack(
        pady=5
    )

    # ========================================================
    # MONITORING STATUS
    # ========================================================

    monitoring_status = tk.Label(
        window,
        text="MONITORING: STOPPED",
        font=("Arial", 12, "bold")
    )

    monitoring_status.pack(
        pady=5
    )

    # ========================================================
    # CONTROL BUTTONS
    # ========================================================

    controls = tk.Frame(
        window
    )

    controls.pack(
        pady=10
    )

    start_button = tk.Button(
        controls,
        text="▶ Start Monitoring",
        command=start_monitoring,
        width=18
    )

    start_button.pack(
        side="left",
        padx=5
    )

    stop_button = tk.Button(
        controls,
        text="■ Stop Monitoring",
        command=stop_monitoring,
        width=18
    )

    stop_button.pack(
        side="left",
        padx=5
    )

    privacy_button = tk.Button(
        controls,
        text="Privacy Info",
        command=show_privacy,
        width=15
    )

    privacy_button.pack(
        side="left",
        padx=5
    )

    # ========================================================
    # TEST INPUT SECTION
    # ========================================================

    input_title = tk.Label(
        window,
        text="1. Controlled Test Input",
        font=("Arial", 14, "bold")
    )

    input_title.pack(
        pady=(15, 5)
    )

    text_area = tk.Text(
        window,
        height=8,
        width=85,
        font=("Arial", 12)
    )

    text_area.pack(
        padx=20,
        pady=5
    )

    text_area.bind(
        "<KeyPress>",
        key_pressed
    )

    status = tk.Label(
        window,
        text="Ready. Start monitoring before typing.",
        font=("Arial", 10)
    )

    status.pack(
        pady=5
    )

    # ========================================================
    # ANALYSIS SECTION
    # ========================================================

    analysis_title = tk.Label(
        window,
        text="2. Live Analysis",
        font=("Arial", 14, "bold")
    )

    analysis_title.pack(
        pady=(15, 5)
    )

    analysis_frame = tk.Frame(
        window
    )

    analysis_frame.pack(
        pady=5
    )

    # Total keystrokes

    tk.Label(
        analysis_frame,
        text="Total Keystrokes"
    ).grid(
        row=0,
        column=0,
        padx=25
    )

    counter_label = tk.Label(
        analysis_frame,
        text="0",
        font=("Arial", 16, "bold")
    )

    counter_label.grid(
        row=1,
        column=0
    )

    # Typing speed

    tk.Label(
        analysis_frame,
        text="Typing Speed"
    ).grid(
        row=0,
        column=1,
        padx=25
    )

    speed_label = tk.Label(
        analysis_frame,
        text="0 KPM",
        font=("Arial", 16, "bold")
    )

    speed_label.grid(
        row=1,
        column=1
    )

    # Elapsed time

    tk.Label(
        analysis_frame,
        text="Elapsed Time"
    ).grid(
        row=0,
        column=2,
        padx=25
    )

    elapsed_label = tk.Label(
        analysis_frame,
        text="0 sec",
        font=("Arial", 16, "bold")
    )

    elapsed_label.grid(
        row=1,
        column=2
    )

    # Last event

    last_key_label = tk.Label(
        window,
        text="Last key event: None"
    )

    last_key_label.pack(
        pady=5
    )

    time_label = tk.Label(
        window,
        text="--:--:--"
    )

    time_label.pack()

    # ========================================================
    # CHARACTER STATISTICS
    # ========================================================

    statistics_title = tk.Label(
        window,
        text="3. Character Statistics",
        font=("Arial", 14, "bold")
    )

    statistics_title.pack(
        pady=(15, 5)
    )

    statistics_frame = tk.Frame(
        window
    )

    statistics_frame.pack()

    labels = [
        ("Letters", 0),
        ("Numbers", 1),
        ("Special", 2),
        ("Spaces", 3),
        ("Backspaces", 4)
    ]

    for name, column in labels:

        tk.Label(
            statistics_frame,
            text=name
        ).grid(
            row=0,
            column=column,
            padx=18
        )

    letters_label = tk.Label(
        statistics_frame,
        text="0",
        font=("Arial", 12, "bold")
    )

    letters_label.grid(
        row=1,
        column=0
    )

    numbers_label = tk.Label(
        statistics_frame,
        text="0",
        font=("Arial", 12, "bold")
    )

    numbers_label.grid(
        row=1,
        column=1
    )

    special_label = tk.Label(
        statistics_frame,
        text="0",
        font=("Arial", 12, "bold")
    )

    special_label.grid(
        row=1,
        column=2
    )

    spaces_label = tk.Label(
        statistics_frame,
        text="0",
        font=("Arial", 12, "bold")
    )

    spaces_label.grid(
        row=1,
        column=3
    )

    backspace_label = tk.Label(
        statistics_frame,
        text="0",
        font=("Arial", 12, "bold")
    )

    backspace_label.grid(
        row=1,
        column=4
    )

    # ========================================================
    # REPORT SECTION
    # ========================================================

    report_title = tk.Label(
        window,
        text="4. Security Research Report",
        font=("Arial", 14, "bold")
    )

    report_title.pack(
        pady=(15, 5)
    )

    report_button = tk.Button(
        window,
        text="Generate Security Report",
        command=generate_report,
        width=25
    )

    report_button.pack(
        pady=5
    )

    report_text = tk.Text(
        window,
        height=12,
        width=85,
        font=("Courier", 10)
    )

    report_text.pack(
        padx=20,
        pady=5
    )

    # ========================================================
    # PRIVACY / DATA CONTROLS
    # ========================================================

    data_title = tk.Label(
        window,
        text="5. Privacy & Data Controls",
        font=("Arial", 14, "bold")
    )

    data_title.pack(
        pady=(15, 5)
    )

    data_controls = tk.Frame(
        window
    )

    data_controls.pack(
        pady=5
    )

    clear_input_button = tk.Button(
        data_controls,
        text="Clear Input",
        command=clear_input,
        width=15
    )

    clear_input_button.pack(
        side="left",
        padx=5
    )

    clear_stats_button = tk.Button(
        data_controls,
        text="Clear Statistics",
        command=clear_statistics,
        width=15
    )

    clear_stats_button.pack(
        side="left",
        padx=5
    )

    clear_all_button = tk.Button(
        data_controls,
        text="Clear Everything",
        command=clear_everything,
        width=18
    )

    clear_all_button.pack(
        side="left",
        padx=5
    )

    # ========================================================
    # FOOTER
    # ========================================================

    footer = tk.Label(
        window,
        text=(
            "Security Research Project • "
            "Controlled Environment • "
            "No Network Transmission"
        ),
        font=("Arial", 9)
    )

    footer.pack(
        pady=15
    )

    # ========================================================
    # START APPLICATION
    # ========================================================

    window.mainloop()


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    main()