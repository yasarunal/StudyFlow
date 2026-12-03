
import customtkinter as ctk
import database


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
database.create_table()
app.title("StudyFlow")
app.geometry("1100x700")
app.minsize(900, 600)

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

# SOL MENÜ
sidebar = ctk.CTkFrame(app, width=220, corner_radius=0)
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)

logo = ctk.CTkLabel(
    sidebar,
    text="StudyFlow",
    font=("Arial", 25, "bold")
)
logo.pack(pady=35)

# ANA İÇERİK ALANI
main_area = ctk.CTkFrame(app, corner_radius=0)
main_area.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)


# SAYFA TEMİZLEME FONKSİYONU
def clear_page():
    for widget in main_area.winfo_children():
        widget.destroy()


# ANA SAYFA


def show_home():
    clear_page()

    from datetime import date

    # Renk paleti
    CARD = "#222636"
    TEXT = "#F1F3F8"
    MUTED = "#A0A8BC"
    BLUE = "#648CFF"
    GREEN = "#35C995"
    RED = "#E36B78"
    ORANGE = "#F0A44B"

    today = date.today()
    today_string = today.isoformat()

    stats = database.get_statistics()
    tasks = database.get_tasks()

    # Kaydırılabilir ana alan
    scroll_frame = ctk.CTkScrollableFrame(
        main_area,
        fg_color="transparent"
    )
    scroll_frame.pack(fill="both", expand=True)

    # Başlık
    ctk.CTkLabel(
        scroll_frame,
        text="Kontrol Paneli",
        font=("Arial", 29, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=30, pady=(25, 3))

    ctk.CTkLabel(
        scroll_frame,
        text="Çalışma durumuna genel bakış.",
        font=("Arial", 13),
        text_color=MUTED
    ).pack(anchor="w", padx=30, pady=(0, 20))

    # İstatistik kartları
    stats_frame = ctk.CTkFrame(
        scroll_frame,
        fg_color="transparent"
    )
    stats_frame.pack(fill="x", padx=23, pady=5)

    stats_frame.grid_columnconfigure((0, 1), weight=1)

    def create_card(title, value, color, column):
        card = ctk.CTkFrame(
            stats_frame,
            fg_color=CARD,
            corner_radius=15,
            height=105
        )
        card.grid(
            row=0,
            column=column,
            padx=7,
            pady=7,
            sticky="ew"
        )
        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 12),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(15, 3))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 28, "bold"),
            text_color=color
        ).pack(anchor="w", padx=18)

    create_card("TOPLAM DERS", stats["courses"], BLUE, 0)
    create_card("TOPLAM GÖREV", stats["tasks"], BLUE, 1)
    create_card("TAMAMLANAN", stats["completed"], GREEN, 0)
    create_card("BEKLEYEN", stats["pending"], ORANGE, 1)

    # Görevleri kategorilere ayır
    pending_tasks = [
        task for task in tasks if task[4] == 0
    ]

    today_tasks = [
        task for task in pending_tasks
        if task[3] == today_string
    ]

    overdue_tasks = [
        task for task in pending_tasks
        if task[3] < today_string
    ]

    priority_order = {
        "Yüksek": 1,
        "Orta": 2,
        "Düşük": 3
    }

    important_tasks = sorted(
        pending_tasks,
        key=lambda task: priority_order.get(task[5], 4)
    )[:3]

    # Görev bölümü oluşturucu
    def create_task_section(title, task_list, color, empty_text):
        section = ctk.CTkFrame(
            scroll_frame,
            fg_color=CARD,
            corner_radius=15
        )
        section.pack(fill="x", padx=30, pady=9)

        ctk.CTkLabel(
            section,
            text=title,
            font=("Arial", 18, "bold"),
            text_color=color
        ).pack(anchor="w", padx=18, pady=(16, 10))

        if not task_list:
            ctk.CTkLabel(
                section,
                text=empty_text,
                font=("Arial", 12),
                text_color=MUTED
            ).pack(anchor="w", padx=18, pady=(0, 17))
            return

        for task in task_list:
            task_id, name, course, due_date, completed, priority = task

            item = ctk.CTkFrame(
                section,
                fg_color="#2B3246",
                corner_radius=10
            )
            item.pack(fill="x", padx=13, pady=5)

            left = ctk.CTkFrame(
                item,
                fg_color="transparent"
            )
            left.pack(side="left", fill="both", expand=True, padx=12, pady=9)

            ctk.CTkLabel(
                left,
                text=name,
                font=("Arial", 13, "bold"),
                text_color=TEXT,
                anchor="w",
                wraplength=350
            ).pack(anchor="w")

            ctk.CTkLabel(
                left,
                text=f"{course}  •  {due_date}  •  {priority}",
                font=("Arial", 10),
                text_color=MUTED
            ).pack(anchor="w", pady=(3, 0))

        ctk.CTkLabel(
            section,
            text="",
            height=3
        ).pack()

    # Bugünkü görevler
    create_task_section(
        "BUGÜN TESLİM EDİLECEKLER",
        today_tasks,
        ORANGE,
        "Bugün teslim edilecek görev bulunmuyor."
    )

    # Geciken görevler
    create_task_section(
        "GECİKEN GÖREVLER",
        overdue_tasks,
        RED,
        "Harika! Gecikmiş görevin bulunmuyor."
    )

    # Öncelikli görevler
    create_task_section(
        "ÖNCELİKLİ GÖREVLER",
        important_tasks,
        BLUE,
        "Henüz bekleyen görevin bulunmuyor."
    )

    # Haftalık ilerleme grafiği
    chart_card = ctk.CTkFrame(
        scroll_frame,
        fg_color=CARD,
        corner_radius=15
    )
    chart_card.pack(fill="x", padx=30, pady=10)

    ctk.CTkLabel(
        chart_card,
        text="Haftalık İlerleme",
        font=("Arial", 19, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=20, pady=(18, 3))

    ctk.CTkLabel(
        chart_card,
        text="Son 7 günde tamamladığın görevler",
        font=("Arial", 11),
        text_color=MUTED
    ).pack(anchor="w", padx=20, pady=(0, 15))

    weekly_data = database.get_weekly_completed_tasks()
    max_count = max(
        (count for _, count in weekly_data),
        default=0
    )

    chart_frame = ctk.CTkFrame(
        chart_card,
        fg_color="transparent"
    )
    chart_frame.pack(fill="x", padx=15, pady=(0, 18))

    chart_frame.grid_columnconfigure(
        tuple(range(7)),
        weight=1
    )

    
    for index, (day, count) in enumerate(weekly_data):
        column_frame = ctk.CTkFrame(
            chart_frame,
            fg_color="transparent"
        )
        column_frame.grid(
            row=0,
            column=index,
            padx=3,
            sticky="nsew"
        )

        ctk.CTkLabel(
            column_frame,
            text=str(count),
            font=("Arial", 11, "bold"),
            text_color=TEXT
        ).pack(pady=(0, 5))

        bar_area = ctk.CTkFrame(
            column_frame,
            fg_color="#343B4E",
            height=105,
            width=30,
            corner_radius=8
        )
        bar_area.pack(pady=3)
        bar_area.pack_propagate(False)

        bar_height = (
            int((count / max_count) * 90)
            if max_count > 0 else 0
        )

        if bar_height > 0:
            bar = ctk.CTkFrame(
                bar_area,
                fg_color=GREEN,
                height=bar_height,
                width=22,
                corner_radius=7
            )
            bar.place(
                relx=0.5,
                rely=1,
                anchor="s"
            )

        ctk.CTkLabel(
            column_frame,
            text=day,
            font=("Arial", 9),
            text_color=MUTED
        ).pack(pady=(5, 0))


    # Alt bilgi
    ctk.CTkLabel(
        scroll_frame,
        text="StudyFlow • Günlük çalışma kontrol panelin",
        font=("Arial", 10),
        text_color=MUTED
    ).pack(pady=18)


# DERSLER SAYFASI


def show_courses():
    clear_page()
    scroll_frame = ctk.CTkScrollableFrame(
    main_area,
    fg_color="transparent",
    scrollbar_button_color="#648CFF",
    scrollbar_button_hover_color="#4D72DB"
)

    scroll_frame.pack(
    fill="both",
    expand=True
)

    CARD = "#222636"
    TEXT = "#F1F3F8"
    MUTED = "#A0A8BC"
    BLUE = "#648CFF"
    GREEN = "#35C995"
    RED = "#E36B78"

    # Sayfa başlığı
    ctk.CTkLabel(
         scroll_frame,
        text="Derslerim",
        font=("Arial", 28, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=30, pady=(25, 3))

    ctk.CTkLabel(
         scroll_frame,
        text="Derslerini yönet ve çalışma ilerlemeni takip et.",
        font=("Arial", 13),
        text_color=MUTED
    ).pack(anchor="w", padx=30, pady=(0, 20))

    # Ders ekleme kartı
    add_card = ctk.CTkFrame(
         scroll_frame,
        fg_color=CARD,
        corner_radius=15
    )
    add_card.pack(fill="x", padx=30, pady=(0, 20))

    ctk.CTkLabel(
        add_card,
        text="Yeni Ders Ekle",
        font=("Arial", 18, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=20, pady=(16, 10))

    form_frame = ctk.CTkFrame(
        add_card,
        fg_color="transparent"
    )
    form_frame.pack(fill="x", padx=20, pady=(0, 5))

    name_entry = ctk.CTkEntry(
        form_frame,
        placeholder_text="Ders adı",
        height=40
    )
    name_entry.pack(
        side="left",
        fill="x",
        expand=True,
        padx=(0, 8)
    )

    code_entry = ctk.CTkEntry(
        form_frame,
        placeholder_text="Ders kodu (İsteğe bağlı)",
        height=40,
        width=170
    )
    code_entry.pack(side="left", padx=8)

    message_label = ctk.CTkLabel(
        add_card,
        text="",
        text_color=RED
    )
    message_label.pack(anchor="w", padx=20, pady=(0, 5))

    def save_course():
        name = name_entry.get().strip()
        code = code_entry.get().strip()

        if not name:
            message_label.configure(
                text="Ders adı zorunludur.",
                text_color=RED
            )
            return

        database.add_course(name, code)
        show_courses()

    ctk.CTkButton(
        form_frame,
        text="Ders Ekle",
        height=40,
        width=110,
        fg_color=BLUE,
        hover_color="#4D72DB",
        command=save_course
    ).pack(side="left", padx=(8, 0))

    # Ders listesi başlığı
    ctk.CTkLabel(
         scroll_frame,
        text="Kayıtlı Dersler",
        font=("Arial", 20, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=30, pady=(5, 12))

    courses = database.get_courses_with_task_stats()

    if not courses:
        empty_card = ctk.CTkFrame(
             scroll_frame,
            fg_color=CARD,
            corner_radius=15
        )
        empty_card.pack(fill="x", padx=30, pady=10)

        ctk.CTkLabel(
            empty_card,
            text="Henüz ders eklemedin.",
            font=("Arial", 17, "bold"),
            text_color=TEXT
        ).pack(pady=(22, 5))

        ctk.CTkLabel(
            empty_card,
            text="Yukarıdaki alandan ilk dersini ekleyebilirsin.",
            font=("Arial", 12),
            text_color=MUTED
        ).pack(pady=(0, 22))

        return

    # Ders kartları
    courses_frame = ctk.CTkFrame(
         scroll_frame,
        fg_color="transparent"
    )
    courses_frame.pack(
        fill="both",
        expand=True,
        padx=23,
        pady=5
    )

    courses_frame.grid_columnconfigure((0, 1), weight=1)

    for index, course in enumerate(courses):
        course_id, name, code, total_tasks, completed_tasks = course

        row = index // 2
        column = index % 2

        progress = (
            completed_tasks / total_tasks
            if total_tasks > 0 else 0
        )

        card = ctk.CTkFrame(
            courses_frame,
            fg_color=CARD,
            corner_radius=15
        )
        card.grid(
            row=row,
            column=column,
            padx=7,
            pady=7,
            sticky="nsew"
        )

        if code:
            ctk.CTkLabel(
                card,
                text=code,
                font=("Arial", 11, "bold"),
                text_color=BLUE
            ).pack(anchor="w", padx=18, pady=(16, 4))

        ctk.CTkLabel(
            card,
            text=name,
            font=("Arial", 18, "bold"),
            text_color=TEXT,
            wraplength=260
        ).pack(anchor="w", padx=18, pady=(16, 3))

        ctk.CTkLabel(
            card,
            text=f"{completed_tasks} / {total_tasks} görev tamamlandı",
            font=("Arial", 12),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(12, 5))

        progress_bar = ctk.CTkProgressBar(
            card,
            height=9,
            progress_color=GREEN,
            fg_color="#343B4E"
        )
        progress_bar.pack(fill="x", padx=18, pady=5)
        progress_bar.set(progress)

        bottom_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        bottom_frame.pack(
            fill="x",
            padx=18,
            pady=(8, 15)
        )

        ctk.CTkLabel(
            bottom_frame,
            text=f"%{progress * 100:.0f} tamamlandı",
            font=("Arial", 11, "bold"),
            text_color=GREEN
        ).pack(side="left")

        if total_tasks == 0:
            ctk.CTkButton(
                bottom_frame,
                text="Dersi Sil",
                width=80,
                height=28,
                fg_color="#713B48",
                hover_color="#914858",
                command=lambda cid=course_id: (
                    database.delete_course(cid),
                    show_courses()
                )
            ).pack(side="right")
        else:
            ctk.CTkLabel(
                bottom_frame,
                text="Görevleri mevcut",
                font=("Arial", 10),
                text_color=MUTED
            ).pack(side="right")


# GÖREVLER SAYFASI

def show_tasks():
    clear_page()

    # Renk paleti
    CARD = "#222636"
    TEXT = "#F1F3F8"
    MUTED = "#A0A8BC"
    BLUE = "#648CFF"
    GREEN = "#35C995"
    RED = "#E36B78"
    ORANGE = "#F0A44B"

    # Kaydırılabilir ana alan
    scroll_frame = ctk.CTkScrollableFrame(
        main_area,
        fg_color="transparent",
        scrollbar_button_color=BLUE,
        scrollbar_button_hover_color="#4D72DB"
    )
    scroll_frame.pack(fill="both", expand=True)

    # Başlık
    ctk.CTkLabel(
        scroll_frame,
        text="Görevlerim",
        font=("Arial", 28, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=30, pady=(25, 3))

    ctk.CTkLabel(
        scroll_frame,
        text="Görevlerini planla, tamamla ve ilerlemeni takip et.",
        font=("Arial", 13),
        text_color=MUTED
    ).pack(anchor="w", padx=30, pady=(0, 20))

    # İstatistik kartları
    stats_frame = ctk.CTkFrame(
        scroll_frame,
        fg_color="transparent"
    )
    stats_frame.pack(fill="x", padx=23, pady=(0, 18))

    stats_frame.grid_columnconfigure((0, 1, 2), weight=1)

    def create_stat_card(column, title, value, color):
        card = ctk.CTkFrame(
            stats_frame,
            fg_color=CARD,
            corner_radius=13,
            height=95
        )
        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="ew"
        )
        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 11),
            text_color=MUTED
        ).pack(anchor="w", padx=15, pady=(13, 2))

        value_label = ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            text_color=color
        )
        value_label.pack(anchor="w", padx=15)

        return value_label

    total_label = create_stat_card(
        0, "TOPLAM GÖREV", 0, BLUE
    )

    pending_label = create_stat_card(
        1, "BEKLEYEN", 0, ORANGE
    )

    completed_label = create_stat_card(
        2, "TAMAMLANAN", 0, GREEN
    )

    # Yeni görev ekleme kartı
    add_card = ctk.CTkFrame(
        scroll_frame,
        fg_color=CARD,
        corner_radius=15
    )
    add_card.pack(fill="x", padx=30, pady=(0, 20))

    ctk.CTkLabel(
        add_card,
        text="Yeni Görev Oluştur",
        font=("Arial", 18, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=20, pady=(17, 12))

    task_title = ctk.CTkEntry(
        add_card,
        placeholder_text="Görev adı (Örn: Python ödevini bitir)",
        height=40
    )
    task_title.pack(fill="x", padx=20, pady=6)

    # Dersleri getir
    saved_courses = database.get_courses()

    course_options = {}

    for course in saved_courses:
        course_id = course[0]
        course_name = course[1]
        course_code = course[2] or ""

        if course_code.strip():
            display_name = f"{course_name} ({course_code})"
        else:
            display_name = course_name

        course_options[display_name] = course_id

    if course_options:
        course_var = ctk.StringVar(
            value=list(course_options.keys())[0]
        )

        course_select = ctk.CTkComboBox(
            add_card,
            values=list(course_options.keys()),
            variable=course_var,
            state="readonly",
            height=40
        )
        course_select.pack(fill="x", padx=20, pady=6)
    else:
        course_var = None

        ctk.CTkLabel(
            add_card,
            text="Önce Derslerim bölümünden bir ders eklemelisin.",
            text_color=ORANGE,
            font=("Arial", 12)
        ).pack(anchor="w", padx=20, pady=8)

    due_date = ctk.CTkEntry(
        add_card,
        placeholder_text="Son tarih (YYYY-AA-GG)",
        height=40
    )

        # Görev önceliği
    priority_var = ctk.StringVar(value="Orta")

    priority_select = ctk.CTkComboBox(
        add_card,
        values=["Yüksek", "Orta", "Düşük"],
        variable=priority_var,
        state="readonly",
        height=40
    )
    priority_select.pack(fill="x", padx=20, pady=6)

    due_date.pack(fill="x", padx=20, pady=6)

    message_label = ctk.CTkLabel(
        add_card,
        text="",
        text_color=RED,
        font=("Arial", 12)
    )
    message_label.pack(anchor="w", padx=20, pady=3)

    # Görev ekleme
    def add_new_task():
        name = task_title.get().strip()
        date = due_date.get().strip()

        if not name:
            message_label.configure(
                text="Görev adı boş bırakılamaz.",
                text_color=RED
            )
            return

        if not course_options:
            message_label.configure(
                text="Önce bir ders eklemelisin.",
                text_color=RED
            )
            return

        if not date:
            message_label.configure(
                text="Son teslim tarihini girmelisin.",
                text_color=RED
            )
            return

        from datetime import datetime

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            message_label.configure(
                text="Tarih formatı hatalı. Örnek: 2026-12-15",
                text_color=RED
            )
            return

        selected_course = course_var.get()
        course_id = course_options[selected_course]

        selected_priority = priority_var.get()

        database.add_task(
            name,
            course_id,
            date,
            selected_priority
        )

        task_title.delete(0, "end")
        due_date.delete(0, "end")
        priority_var.set("Orta")

        message_label.configure(
            text="Görev başarıyla eklendi!",
            text_color=GREEN
        )

        refresh_tasks()

    ctk.CTkButton(
        add_card,
        text="Görev Ekle",
        height=40,
        fg_color=BLUE,
        hover_color="#4D72DB",
        command=add_new_task
    ).pack(fill="x", padx=20, pady=(8, 18))

    # Görev listesi başlığı
    ctk.CTkLabel(
        scroll_frame,
        text="Görev Listem",
        font=("Arial", 20, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=30, pady=(5, 12))

    # Filtre alanı
    filter_frame = ctk.CTkFrame(
        scroll_frame,
        fg_color="transparent"
    )
    filter_frame.pack(fill="x", padx=30, pady=(0, 12))

    current_filter = {"value": "all"}

    task_list = ctk.CTkFrame(
        scroll_frame,
        fg_color="transparent"
    )
    task_list.pack(fill="x", padx=23, pady=(0, 20))

    def set_filter(value):
        current_filter["value"] = value
        refresh_tasks()

    ctk.CTkButton(
        filter_frame,
        text="Tümü",
        width=85,
        height=32,
        fg_color=BLUE,
        hover_color="#4D72DB",
        command=lambda: set_filter("all")
    ).pack(side="left", padx=(0, 7))

    ctk.CTkButton(
        filter_frame,
        text="Bekleyen",
        width=95,
        height=32,
        fg_color="#343B4E",
        hover_color="#454F67",
        command=lambda: set_filter("pending")
    ).pack(side="left", padx=7)

    ctk.CTkButton(
        filter_frame,
        text="Tamamlanan",
        width=110,
        height=32,
        fg_color="#343B4E",
        hover_color="#454F67",
        command=lambda: set_filter("completed")
    ).pack(side="left", padx=7)

    # Görev arama alanı
    search_entry = ctk.CTkEntry(
        filter_frame,
        placeholder_text="Görev veya ders ara...",
        height=32,
        width=230
    )
    search_entry.pack(side="right", padx=(7, 0))
    search_entry.bind(
        "<KeyRelease>",
        lambda event: refresh_tasks()
    )

    # Görevi tamamla
    def complete_saved_task(task_id):
        database.complete_task(task_id)
        refresh_tasks()

    # Görevi sil
    def delete_saved_task(task_id):
        database.delete_task(task_id)
        refresh_tasks()

    # Görevi düzenle
    def edit_saved_task(task_id):
        task_data = database.get_task_details(task_id)

        if not task_data:
            return

        _, old_title, old_course_id, old_date, _, old_priority = task_data

        edit_window = ctk.CTkToplevel()
        edit_window.title("Görevi Düzenle")
        edit_window.geometry("420x380")
        edit_window.resizable(False, False)
        edit_window.configure(fg_color=CARD)
        edit_window.grab_set()

        ctk.CTkLabel(
            edit_window,
            text="Görevi Düzenle",
            font=("Arial", 22, "bold"),
            text_color=TEXT
        ).pack(pady=(25, 15))

        title_entry = ctk.CTkEntry(
            edit_window,
            placeholder_text="Görev adı",
            height=40
        )
        title_entry.pack(fill="x", padx=30, pady=8)
        title_entry.insert(0, old_title)

        course_names = list(course_options.keys())

        selected_course = next(
            (
                name for name, cid in course_options.items()
                if cid == old_course_id
            ),
            course_names[0]
        )

        course_var_edit = ctk.StringVar(value=selected_course)

        course_select_edit = ctk.CTkComboBox(
            edit_window,
            values=course_names,
            variable=course_var_edit,
            state="readonly",
            height=40
        )
        course_select_edit.pack(fill="x", padx=30, pady=8)

        date_entry = ctk.CTkEntry(
            edit_window,
            placeholder_text="Son tarih (YYYY-AA-GG)",
            height=40
        )
        date_entry.pack(fill="x", padx=30, pady=8)
        date_entry.insert(0, old_date)

        error_label = ctk.CTkLabel(
            edit_window,
            text="",
            text_color=RED,
            font=("Arial", 12)
        )
        error_label.pack(pady=5)

        def save_changes():
            from datetime import datetime

            new_title = title_entry.get().strip()
            new_date = date_entry.get().strip()

            if not new_title:
                error_label.configure(text="Görev adı boş bırakılamaz.")
                return

            try:
                datetime.strptime(new_date, "%Y-%m-%d")
            except ValueError:
                error_label.configure(
                    text="Tarih formatı hatalı. Örnek: 2026-12-15"
                )
                return

            new_course_id = course_options[course_var_edit.get()]

            database.update_task(
                task_id,
                new_title,
                new_course_id,
                new_date
            )

            edit_window.destroy()
            refresh_tasks()

        ctk.CTkButton(
            edit_window,
            text="Değişiklikleri Kaydet",
            height=40,
            fg_color=BLUE,
            hover_color="#4D72DB",
            command=save_changes
        ).pack(fill="x", padx=30, pady=(12, 20))


    # Görevleri yenile
    def refresh_tasks():
        for widget in task_list.winfo_children():
            widget.destroy()

        saved_tasks = database.get_tasks()

        total = len(saved_tasks)
        completed = sum(1 for task in saved_tasks if task[4] == 1)
        pending = total - completed

        total_label.configure(text=str(total))
        pending_label.configure(text=str(pending))
        completed_label.configure(text=str(completed))

        if current_filter["value"] == "pending":
            visible_tasks = [
                task for task in saved_tasks if task[4] == 0
            ]
        elif current_filter["value"] == "completed":
            visible_tasks = [
                task for task in saved_tasks if task[4] == 1
            ]
        else:
            visible_tasks = saved_tasks

        # Önceliğe göre sırala
        priority_order = {
            "Yüksek": 1,
            "Orta": 2,
            "Düşük": 3
        }

        visible_tasks.sort(
            key=lambda task: priority_order.get(task[5], 4)
        )




        # Arama metnine göre görevleri daralt
        search_query = search_entry.get().strip().casefold()

        if search_query:
            visible_tasks = [
                task for task in visible_tasks
                if search_query in (
                    f"{task[1]} {task[2]} {task[3]}"
                ).casefold()
            ]

        if not visible_tasks:
            empty_card = ctk.CTkFrame(
                task_list,
                fg_color=CARD,
                corner_radius=13
            )
            empty_card.pack(fill="x", padx=7, pady=7)

            if not saved_tasks:
                empty_text = "Henüz görev eklenmemiş."
            elif search_query:
                empty_text = "Aramana uygun görev bulunamadı."
            else:
                empty_text = "Bu filtrede gösterilecek görev yok."

            ctk.CTkLabel(
                empty_card,
                text=empty_text,
                font=("Arial", 14),
                text_color=MUTED
            ).pack(pady=25)

            return

        for task in visible_tasks:
            task_id, name, course, date, is_completed, priority = task

            task_card = ctk.CTkFrame(
                task_list,
                fg_color=CARD,
                corner_radius=13
            )
            task_card.pack(fill="x", padx=7, pady=6)

            top_frame = ctk.CTkFrame(
                task_card,
                fg_color="transparent"
            )
            top_frame.pack(fill="x", padx=16, pady=(13, 5))

            task_color = GREEN if is_completed else BLUE

            # Teslim tarihi kontrolü
            from datetime import date as date_class

            today = date_class.today()
            task_due_date = date_class.fromisoformat(date)

            if is_completed:
                deadline_text = "TAMAMLANDI"
                deadline_color = GREEN
            elif task_due_date < today:
                deadline_text = "GECİKTİ"
                deadline_color = RED
            elif task_due_date == today:
                deadline_text = "BUGÜN TESLİM"
                deadline_color = ORANGE
            else:
                deadline_text = "ZAMANINDA"
                deadline_color = GREEN

            # Öncelik rengi
            priority_colors = {
                "Yüksek": RED,
                "Orta": ORANGE,
                "Düşük": GREEN
            }

            priority_color = priority_colors.get(priority, MUTED)

            # Görev adı
            ctk.CTkLabel(
                top_frame,
                text=name,
                font=("Arial", 15, "bold"),
                text_color=task_color,
                wraplength=350
            ).pack(side="left", anchor="w")

            # Öncelik etiketi
            ctk.CTkLabel(
                top_frame,
                text=f"ÖNCELİK: {priority.upper()}",
                font=("Arial", 10, "bold"),
                text_color=priority_color
            ).pack(side="left", padx=10)

            # Görev durumu
            status_text = "TAMAMLANDI" if is_completed else "BEKLİYOR"

            ctk.CTkLabel(
                top_frame,
                text=status_text,
                font=("Arial", 10, "bold"),
                text_color=GREEN if is_completed else ORANGE
            ).pack(side="right", padx=(5, 0))

            # Teslim tarihi durumu
            ctk.CTkLabel(
                top_frame,
                text=deadline_text,
                font=("Arial", 10, "bold"),
                text_color=deadline_color
            ).pack(side="right", padx=10)

            # Ders ve son tarih
            ctk.CTkLabel(
                task_card,
                text=f"Ders: {course}     |     Son tarih: {date}",
                font=("Arial", 12),
                text_color=MUTED
            ).pack(anchor="w", padx=16, pady=(3, 10))

            button_frame = ctk.CTkFrame(
                task_card,
                fg_color="transparent"
            )
            button_frame.pack(
                fill="x",
                padx=16,
                pady=(0, 13)
            )

            ctk.CTkButton(
              button_frame,
              text="Düzenle",
               width=85,
              height=30,
             fg_color="#45577F",
                  hover_color="#596F9E",
                   command=lambda tid=task_id: edit_saved_task(tid)
                ).pack(side="right", padx=4)

            if not is_completed:
                ctk.CTkButton(
                    button_frame,
                    text="Tamamla",
                    width=95,
                    height=30,
                    fg_color=GREEN,
                    hover_color="#27A97C",
                    command=lambda tid=task_id: complete_saved_task(tid)
                ).pack(side="right", padx=4)

            ctk.CTkButton(
                button_frame,
                text="Sil",
                width=65,
                height=30,
                fg_color="#713B48",
                hover_color="#914858",
                command=lambda tid=task_id: delete_saved_task(tid)
            ).pack(side="right", padx=4)

    refresh_tasks()


# İSTATİSTİKLER SAYFASI


def show_statistics():
    clear_page()

    # Ana renkler
    BG = "#171923"
    CARD = "#222636"
    TEXT = "#F1F3F8"
    MUTED = "#A0A8BC"
    BLUE = "#648CFF"
    GREEN = "#35C995"
    ORANGE = "#F0A44B"

    # İstatistikleri veritabanından al
    stats = database.get_statistics()

    total = stats["tasks"]
    completed = stats["completed"]
    pending = stats["pending"]

    completion_rate = completed / total if total > 0 else 0

    # Kaydırılabilir ana alan
    scroll_frame = ctk.CTkScrollableFrame(
        main_area,
        fg_color="transparent"
    )
    scroll_frame.pack(fill="both", expand=True)

    # Başlık
    header = ctk.CTkFrame(
        scroll_frame,
        fg_color="transparent"
    )
    header.pack(fill="x", padx=30, pady=(25, 5))

    ctk.CTkLabel(
        header,
        text="Çalışma Analizi",
        font=("Arial", 28, "bold"),
        text_color=TEXT
    ).pack(anchor="w")

    ctk.CTkLabel(
        header,
        text="Ders ve görev performansına genel bakış",
        font=("Arial", 13),
        text_color=MUTED
    ).pack(anchor="w", pady=(5, 0))

    # Üç istatistik kartı
    cards_frame = ctk.CTkFrame(
        scroll_frame,
        fg_color="transparent"
    )
    cards_frame.pack(fill="x", padx=25, pady=20)

    cards_frame.grid_columnconfigure((0, 1, 2), weight=1)

    def create_stat_card(column, title, value, subtitle, color):
        card = ctk.CTkFrame(
            cards_frame,
            fg_color=CARD,
            corner_radius=15,
            height=125
        )
        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="nsew"
        )
        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 13),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(16, 3))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 29, "bold"),
            text_color=color
        ).pack(anchor="w", padx=18)

        ctk.CTkLabel(
            card,
            text=subtitle,
            font=("Arial", 11),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(2, 0))

    create_stat_card(
        0, "TOPLAM GÖREV", total,
        "Oluşturduğun tüm görevler", BLUE
    )

    create_stat_card(
        1, "TAMAMLANAN", completed,
        "Başarıyla bitirilen görevler", GREEN
    )

    create_stat_card(
        2, "BEKLEYEN", pending,
        "Henüz tamamlanmamış görevler", ORANGE
    )

    # Genel ilerleme alanı
    progress_card = ctk.CTkFrame(
        scroll_frame,
        fg_color=CARD,
        corner_radius=15
    )
    progress_card.pack(fill="x", padx=32, pady=8)

    ctk.CTkLabel(
        progress_card,
        text="Genel Tamamlanma Oranı",
        font=("Arial", 18, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=22, pady=(18, 5))

    progress_info = ctk.CTkFrame(
        progress_card,
        fg_color="transparent"
    )
    progress_info.pack(fill="x", padx=22, pady=(5, 8))

    ctk.CTkLabel(
        progress_info,
        text="Görev ilerlemesi",
        font=("Arial", 12),
        text_color=MUTED
    ).pack(side="left")

    ctk.CTkLabel(
        progress_info,
        text=f"%{completion_rate * 100:.1f}",
        font=("Arial", 17, "bold"),
        text_color=GREEN
    ).pack(side="right")

    progress_bar = ctk.CTkProgressBar(
        progress_card,
        height=13,
        corner_radius=10,
        progress_color=GREEN,
        fg_color="#343B4E"
    )
    progress_bar.pack(fill="x", padx=22, pady=(3, 10))
    progress_bar.set(completion_rate)

    ctk.CTkLabel(
        progress_card,
        text=f"{completed} / {total} görev tamamlandı",
        font=("Arial", 11),
        text_color=MUTED
    ).pack(anchor="w", padx=22, pady=(0, 18))

    # Derslere göre görev dağılımı
    course_card = ctk.CTkFrame(
        scroll_frame,
        fg_color=CARD,
        corner_radius=15
    )
    course_card.pack(fill="x", padx=32, pady=15)

    ctk.CTkLabel(
        course_card,
        text="Derslere Göre Görev Dağılımı",
        font=("Arial", 18, "bold"),
        text_color=TEXT
    ).pack(anchor="w", padx=22, pady=(18, 12))

    course_data = database.get_course_task_statistics()

    if course_data:
        max_tasks = max(
            (task_count for _, task_count in course_data),
            default=1
        )
        max_tasks = max(max_tasks, 1)

        for course_name, task_count in course_data:
            row = ctk.CTkFrame(
                course_card,
                fg_color="transparent"
            )
            row.pack(fill="x", padx=22, pady=9)

            info = ctk.CTkFrame(
                row,
                fg_color="transparent"
            )
            info.pack(fill="x")

            ctk.CTkLabel(
                info,
                text=course_name,
                font=("Arial", 13, "bold"),
                text_color=TEXT
            ).pack(side="left")

            ctk.CTkLabel(
                info,
                text=f"{task_count} görev",
                font=("Arial", 12),
                text_color=MUTED
            ).pack(side="right")

            bar = ctk.CTkProgressBar(
                row,
                height=8,
                corner_radius=8,
                progress_color=BLUE,
                fg_color="#343B4E"
            )
            bar.pack(fill="x", pady=(8, 2))

            bar.set(task_count / max_tasks)

    else:
        ctk.CTkLabel(
            course_card,
            text="Henüz ders eklenmemiş.",
            font=("Arial", 13),
            text_color=MUTED
        ).pack(anchor="w", padx=22, pady=(5, 20))

    # Alt bilgi
    ctk.CTkLabel(
        scroll_frame,
        text="StudyFlow • Çalışma verilerin burada görüntülenir.",
        font=("Arial", 10),
        text_color=MUTED
    ).pack(pady=15)


# MENÜ BUTONLARI
menu_items = [
    ("Ana Sayfa", show_home),
    ("Derslerim", show_courses),
    ("Görevlerim", show_tasks),
    ("İstatistikler", show_statistics)
]

for text, command in menu_items:
    button = ctk.CTkButton(
        sidebar,
        text=text,
        height=42,
        anchor="w",
        command=command
    )
    button.pack(fill="x", padx=15, pady=7)


# UYGULAMAYI ANA SAYFADA BAŞLAT
show_home()

app.mainloop()
