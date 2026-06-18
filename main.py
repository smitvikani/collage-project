from connestion import con, cursor
import customtkinter as ctk
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime

# ==========================================
# EXACT PHOTO-MATCHING DARK THEME SETTINGS
# ==========================================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG_MAIN = "#0B1120"        # Very Deep Navy Blue (App Background)
SIDEBAR_BG = "#0F172A"     # Slightly lighter for Sidebar
CARD_BG = "#1E293B"        # Card background
ACCENT = "#3B82F6"         # Blue Accent
TEXT_MAIN = "#F8FAFC"      # Pure White
TEXT_MUTED = "#94A3B8"     # Light Slate Gray
BTN_SAVE = "#10B981"       # Emerald Green
BTN_UPDATE = "#F59E0B"     # Amber
BTN_DELETE = "#EF4444"     # Rose Red

class CollegeManagementApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("College Management System")
        self.geometry("1450x900+50+10")
        self.configure(fg_color=BG_MAIN)
        self.minsize(1300, 750)
        
        self.modules = {
            "College": {"table": "collage", "disp": ["College Name", "Address", "Mobile No.", "Gmail"], "db": ["collage_name", "collage_address", "mo_no", "co_gmail"], "target": 0},
            "Department": {"table": "Department", "disp": ["Department Name", "HOD Name", "College ID"], "db": ["dept_name", "hod_name", "collage_id"], "target": 0},
            "Course": {"table": "Course", "disp": ["Course Name", "Duration", "Fees", "Dept ID"], "db": ["course_name", "Duration", "fees", "dept_id"], "target": 0},
            "Subject": {"table": "Subject", "disp": ["Subject Name", "Credits", "Semester", "Course ID"], "db": ["sub_name", "credits", "semester", "course_id"], "target": 0},
            "Faculty": {"table": "Faculty", "disp": ["Faculty Name", "Sub ID", "Sub Name", "Qualification", "Experience", "Salary", "FK Sub ID"], "db": ["faculty_name", "subject_id", "subject_name", "qualification", "experince", "salary", "sub_id"], "target": 0},
            "Student": {"table": "Student", "disp": ["Student Name", "Gender", "DOB", "Mobile", "Email", "Semester", "Course ID"], "db": ["stu_name", "stu_gender", "stu_DOB", "stu_mo_no", "stu_email", "stu_semester", "course_id"], "target": 0},
            "Attendance": {"table": "Attendance", "disp": ["Date", "Student ID", "Subject ID"], "db": ["Attendance_date", "stu_id", "sub_id"], "target": 0},
            "Exam": {"table": "Exam", "disp": ["Exam Name", "Total Marks", "Subject ID"], "db": ["exam_name", "totle_marks", "sub_id"], "target": 0},
            "Result": {"table": "Result", "disp": ["Marks", "Grade", "Student ID", "Exam ID"], "db": ["marks", "grade", "stud_id", "exam_id"], "target": 1},
            "Fees": {"table": "Fees", "disp": ["Amount", "Payment Date", "Status", "Student ID"], "db": ["fees_amount", "payment_date", "payment_stuats", "stud_id"], "target": 1},
            "Library": {"table": "Library", "disp": ["Library Name", "Librarian Name", "College ID"], "db": ["libary_name", "librarian_name", "collage_id"], "target": 0},
            "Book": {"table": "Book", "disp": ["Book Name", "Author", "Price", "Library ID"], "db": ["book_name", "author", "price", "libary_id"], "target": 0}
        }

        self.nav_buttons = {}
        
        # એપ ચાલુ થાય એટલે સૌથી પહેલાં લોગિન પેજ બતાવો
        self.show_login_page()

    # ==========================================
    # LOGIN SYSTEM
    # ==========================================
    def show_login_page(self):
        # જૂનું બધું ક્લિયર કરો (ખાસ કરીને લોગઆઉટ વખતે)
        for widget in self.winfo_children():
            widget.destroy()
            
        # ગ્રીડ વજન રીસેટ કરો
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_rowconfigure(0, weight=1)

        # Login Card Frame
        self.login_frame = ctk.CTkFrame(self, fg_color=CARD_BG, corner_radius=20, width=420, height=520)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")
        self.login_frame.pack_propagate(False)

        # Logo / Title
        logo_bg = ctk.CTkFrame(self.login_frame, fg_color="#2563EB", width=65, height=65, corner_radius=15)
        logo_bg.pack(pady=(45, 15))
        logo_bg.pack_propagate(False)
        ctk.CTkLabel(logo_bg, text="🎓", font=("Segoe UI", 32)).place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(self.login_frame, text="Welcome Back", font=("Segoe UI Black", 26), text_color=TEXT_MAIN).pack()
        ctk.CTkLabel(self.login_frame, text="Sign in to Admin Dashboard", font=("Segoe UI", 13), text_color=TEXT_MUTED).pack(pady=(0, 35))

        # Inputs
        self.user_entry = ctk.CTkEntry(self.login_frame, placeholder_text="Username (admine)", width=320, height=50, font=("Segoe UI", 15), corner_radius=10, fg_color=BG_MAIN, border_color="#334155", text_color=TEXT_MAIN)
        self.user_entry.pack(pady=10)

        self.pass_entry = ctk.CTkEntry(self.login_frame, placeholder_text="Password", show="•", width=320, height=50, font=("Segoe UI", 15), corner_radius=10, fg_color=BG_MAIN, border_color="#334155", text_color=TEXT_MAIN)
        self.pass_entry.pack(pady=10)

        # Error Message Label (Hidden initially)
        self.error_label = ctk.CTkLabel(self.login_frame, text="", text_color=BTN_DELETE, font=("Segoe UI", 13, "bold"))
        self.error_label.pack(pady=5)

        # Login Button
        login_btn = ctk.CTkButton(self.login_frame, text="Secure Login →", width=320, height=50, font=("Segoe UI", 16, "bold"), fg_color=ACCENT, hover_color="#2563EB", corner_radius=10, command=self.verify_login)
        login_btn.pack(pady=(15, 20))
        
        # Enter કી દબાવવાથી પણ લોગિન થાય તે માટે
        self.bind('<Return>', lambda event: self.verify_login())

    def verify_login(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        # Credentials check
        if username == "admine" and password == "admine123":
            # સફળ લોગિન
            self.unbind('<Return>') # Enter કી ની ઇવેન્ટ હટાવો
            self.start_main_app()
        else:
            # એરર મેસેજ
            self.error_label.configure(text="❌ Invalid Username or Password!")
            self.pass_entry.delete(0, 'end') # પાસવર્ડ ભૂંસી નાખો

    def logout_system(self):
        if messagebox.askyesno("Confirm Logout", "Are you sure you want to log out of the system?"):
            self.show_login_page()

    # ==========================================
    # MAIN APP INITIALIZATION
    # ==========================================
    def start_main_app(self):
        # લોગિન ફ્રેમ હટાવો
        for widget in self.winfo_children():
            widget.destroy()

        # મેઈન સ્ક્રીન માટે ગ્રીડ ગોઠવો
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)

        self.setup_sidebar()
        
        self.main_container = ctk.CTkFrame(self, fg_color=BG_MAIN, corner_radius=0)
        self.main_container.grid(row=0, column=1, sticky="nsew", padx=25, pady=25)
        self.main_container.grid_rowconfigure(1, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)
        
        self.setup_treeview_style()
        self.show_dashboard()

    def get_table_count(self, table_name):
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            return cursor.fetchone()[0]
        except Exception:
            return 0

    def setup_treeview_style(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background=SIDEBAR_BG, foreground=TEXT_MAIN, rowheight=40, fieldbackground=SIDEBAR_BG, borderwidth=0, font=("Segoe UI", 11))
        style.map('Treeview', background=[('selected', ACCENT)], foreground=[('selected', 'white')])
        style.configure("Treeview.Heading", background=CARD_BG, foreground=TEXT_MAIN, relief="flat", font=("Segoe UI", 12, "bold"), padding=(10, 10))

    def setup_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, fg_color=SIDEBAR_BG, corner_radius=0, width=280)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(2, weight=1)
        self.sidebar.grid_propagate(False)
        
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.grid(row=0, column=0, pady=(30, 25), padx=25, sticky="ew")
        ctk.CTkLabel(logo_frame, text="🎓 COLLEGE", font=("Segoe UI Black", 22), text_color=TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(logo_frame, text="MANAGEMENT SYSTEM", font=("Segoe UI", 10, "bold"), text_color=TEXT_MUTED).pack(anchor="w", padx=2)

        self.btn_dashboard = ctk.CTkButton(
            self.sidebar, text="🏠   Dashboard", anchor="w", fg_color="transparent", 
            text_color=TEXT_MAIN, hover_color=ACCENT, font=("Segoe UI", 15, "bold"), height=45, corner_radius=10,
            command=self.show_dashboard
        )
        self.btn_dashboard.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="ew")

        self.nav_scroll = ctk.CTkScrollableFrame(self.sidebar, fg_color="transparent")
        self.nav_scroll.grid(row=2, column=0, sticky="nsew", padx=10)

        icons = ["🏫", "🏢", "📚", "📖", "👨‍🏫", "🎓", "📅", "📝", "📊", "💰", "📚", "📕"]
        
        for i, mod_name in enumerate(self.modules.keys()):
            btn = ctk.CTkButton(
                self.nav_scroll, text=f"{icons[i]}   {mod_name}", anchor="w", 
                height=42, corner_radius=8, fg_color="transparent", 
                text_color=TEXT_MUTED, hover_color=CARD_BG, font=("Segoe UI", 14),
                command=lambda m=mod_name: self.load_module(m)
            )
            btn.pack(fill="x", pady=2, padx=5)
            self.nav_buttons[mod_name] = btn 

        # Logout button updated to call logout_system
        ctk.CTkButton(
            self.sidebar, text="🚪 Logout", anchor="w", height=45, corner_radius=10,
            fg_color="transparent", border_width=1, border_color="#334155", text_color=BTN_DELETE, 
            hover_color="#334155", font=("Segoe UI", 14, "bold"), command=self.logout_system
        ).grid(row=3, column=0, padx=20, pady=25, sticky="ew")

    def highlight_sidebar(self, active_module):
        if hasattr(self, 'btn_dashboard'):
            if active_module == "Dashboard":
                self.btn_dashboard.configure(fg_color=ACCENT, text_color="#FFFFFF")
            else:
                self.btn_dashboard.configure(fg_color="transparent", text_color=TEXT_MAIN)
                
            for name, btn in self.nav_buttons.items():
                if name == active_module:
                    btn.configure(fg_color=CARD_BG, text_color="#FFFFFF", font=("Segoe UI", 14, "bold"))
                else:
                    btn.configure(fg_color="transparent", text_color=TEXT_MUTED, font=("Segoe UI", 14))

    def clear_main_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def update_live_time(self):
        try:
            if hasattr(self, 'lbl_live_time') and self.lbl_live_time.winfo_exists():
                now = datetime.now()
                time_str = now.strftime("🟢 Live  •  %d %b %Y  •  %I:%M:%S %p")
                self.lbl_live_time.configure(text=time_str)
                self.after(1000, self.update_live_time)
        except Exception:
            pass

    def show_dashboard(self):
        self.highlight_sidebar("Dashboard")
        self.clear_main_container()
        
        dashboard_scroll = ctk.CTkScrollableFrame(self.main_container, fg_color="transparent")
        dashboard_scroll.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(dashboard_scroll, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 25))
        header_frame.grid_columnconfigure(0, weight=1)
        
        title_box = ctk.CTkFrame(header_frame, fg_color="transparent")
        title_box.grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(title_box, text="Welcome back, Admin! 👋", font=("Segoe UI", 28, "bold"), text_color="#FFFFFF").pack(anchor="w")
        ctk.CTkLabel(title_box, text="Here's what's happening in your college.", font=("Segoe UI", 14), text_color=TEXT_MUTED).pack(anchor="w")
        
        self.live_badge = ctk.CTkFrame(header_frame, fg_color="#1E293B", corner_radius=20, border_color="#3B82F6", border_width=1)
        self.live_badge.grid(row=0, column=1, sticky="e")
        
        self.lbl_live_time = ctk.CTkLabel(self.live_badge, text="", font=("Segoe UI", 13, "bold"), text_color="#60A5FA")
        self.lbl_live_time.pack(padx=18, pady=6)
        
        self.update_live_time()

        stats_frame = ctk.CTkFrame(dashboard_scroll, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 25))
        stats_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="a")

        def create_stat_card(parent, row, col, title, count, icon, icon_bg, trend, trend_color):
            card = ctk.CTkFrame(parent, fg_color=CARD_BG, corner_radius=12, height=130)
            card.grid(row=row, column=col, padx=8, sticky="nsew")
            card.grid_propagate(False)
            
            top_half = ctk.CTkFrame(card, fg_color="transparent")
            top_half.pack(fill="x", padx=20, pady=20)
            
            icon_box = ctk.CTkFrame(top_half, fg_color=icon_bg, width=48, height=48, corner_radius=12)
            icon_box.pack(side="left")
            icon_box.pack_propagate(False)
            ctk.CTkLabel(icon_box, text=icon, font=("Segoe UI", 22)).place(relx=0.5, rely=0.5, anchor="center")
            
            text_box = ctk.CTkFrame(top_half, fg_color="transparent")
            text_box.pack(side="left", padx=15)
            ctk.CTkLabel(text_box, text=title, font=("Segoe UI", 14), text_color=TEXT_MUTED).pack(anchor="w")
            ctk.CTkLabel(text_box, text=str(count), font=("Segoe UI", 28, "bold"), text_color="#FFFFFF").pack(anchor="w", pady=(0,0))
            
            ctk.CTkLabel(card, text=trend, font=("Segoe UI", 12, "bold"), text_color=trend_color).pack(anchor="w", padx=20)

        stu_count = self.get_table_count("Student")
        fac_count = self.get_table_count("Faculty")
        crs_count = self.get_table_count("Course")

        create_stat_card(stats_frame, 0, 0, "Students", stu_count, "👥", "#4C1D95", "↑ 2 today", "#34D399")
        create_stat_card(stats_frame, 0, 1, "Faculty", fac_count, "👨‍🏫", "#1E3A8A", "↑ 1 today", "#34D399")
        create_stat_card(stats_frame, 0, 2, "Courses", crs_count, "📖", "#064E3B", "No change", TEXT_MUTED)
        create_stat_card(stats_frame, 0, 3, "Fees Due", "₹18,500", "₹", "#78350F", "↑ ₹2,000 today", "#34D399")

        mid_frame = ctk.CTkFrame(dashboard_scroll, fg_color="transparent")
        mid_frame.pack(fill="both", expand=True, pady=(0, 25))
        mid_frame.grid_columnconfigure(0, weight=7, uniform="b")
        mid_frame.grid_columnconfigure(1, weight=3, uniform="b")
        mid_frame.grid_rowconfigure(0, weight=1)

        # LEFT COLUMN
        act_card = ctk.CTkFrame(mid_frame, fg_color=CARD_BG, corner_radius=12)
        act_card.grid(row=0, column=0, sticky="nsew", padx=(8, 8))
        
        act_header = ctk.CTkFrame(act_card, fg_color="transparent")
        act_header.pack(fill="x", padx=25, pady=20)
        ctk.CTkLabel(act_header, text="Recent Activities", font=("Segoe UI", 18, "bold"), text_color="#FFFFFF").pack(side="left")
        ctk.CTkButton(act_header, text="View All", width=70, height=26, fg_color="transparent", border_width=1, border_color="#334155", text_color=TEXT_MUTED).pack(side="right")
        
        def add_activity(parent, icon, bg_color, title, subtitle, time_text, badge_color):
            item = ctk.CTkFrame(parent, fg_color="transparent")
            item.pack(fill="x", padx=25, pady=12)
            
            icon_box = ctk.CTkFrame(item, width=40, height=40, corner_radius=20, fg_color=bg_color)
            icon_box.pack(side="left")
            icon_box.pack_propagate(False)
            ctk.CTkLabel(icon_box, text=icon, font=("Segoe UI", 16)).place(relx=0.5, rely=0.5, anchor="center")
            
            text_box = ctk.CTkFrame(item, fg_color="transparent")
            text_box.pack(side="left", padx=15)
            ctk.CTkLabel(text_box, text=title, font=("Segoe UI", 15), text_color="#FFFFFF").pack(anchor="w")
            ctk.CTkLabel(text_box, text=subtitle, font=("Segoe UI", 12), text_color=TEXT_MUTED).pack(anchor="w")
            
            right_box = ctk.CTkFrame(item, fg_color="transparent")
            right_box.pack(side="right")
            ctk.CTkLabel(right_box, text=time_text, font=("Segoe UI", 12), text_color=TEXT_MUTED).pack(anchor="e")
            badge = ctk.CTkFrame(right_box, fg_color="transparent", border_width=1, border_color=badge_color[0], corner_radius=5)
            badge.pack(anchor="e", pady=(3,0))
            ctk.CTkLabel(badge, text=badge_color[1], font=("Segoe UI", 10), text_color=badge_color[0]).pack(padx=6, pady=2)

        add_activity(act_card, "👤", "#4C1D95", "New student added", "Rahul Patel has been added", "10:22 AM", ("#C084FC", "Just now"))
        add_activity(act_card, "₹", "#065F46", "Fee payment received", "Payment of ₹5,000 received from Amit", "10:15 AM", ("#34D399", "9 min ago"))
        add_activity(act_card, "📅", "#1E3A8A", "Exam scheduled", "Internal Test scheduled for BCA Sem 2", "09:45 AM", ("#60A5FA", "39 min ago"))
        add_activity(act_card, "📖", "#9A3412", "New book added", "Python Programming added in Library", "09:10 AM", ("#FBBF24", "1 hr ago"))

        # RIGHT COLUMN
        sch_card = ctk.CTkFrame(mid_frame, fg_color=CARD_BG, corner_radius=12)
        sch_card.grid(row=0, column=1, sticky="nsew", padx=(8, 8))
        
        sch_header = ctk.CTkFrame(sch_card, fg_color="transparent")
        sch_header.pack(fill="x", padx=15, pady=20)
        ctk.CTkLabel(sch_header, text="Today's Schedule", font=("Segoe UI", 16, "bold"), text_color="#FFFFFF").pack(side="left")
        ctk.CTkButton(sch_header, text="Calendar", width=70, height=24, fg_color="transparent", border_width=1, border_color="#334155", text_color=TEXT_MUTED).pack(side="right")

        def add_schedule(parent, time_top, time_bot, title, room, in_time, color):
            item = ctk.CTkFrame(parent, fg_color="#0F172A", corner_radius=8, border_width=1, border_color="#334155")
            item.pack(fill="x", padx=15, pady=6)
            
            time_box = ctk.CTkFrame(item, width=45, fg_color="transparent")
            time_box.pack(side="left", padx=10, pady=10)
            ctk.CTkLabel(time_box, text=time_top, font=("Segoe UI", 13, "bold"), text_color="#FFFFFF").pack()
            ctk.CTkLabel(time_box, text=time_bot, font=("Segoe UI", 11), text_color=TEXT_MUTED).pack()
            
            line = ctk.CTkFrame(item, width=2, fg_color="#334155")
            line.pack(side="left", fill="y", pady=10)
            
            text_box = ctk.CTkFrame(item, fg_color="transparent")
            text_box.pack(side="left", padx=15, pady=10)
            ctk.CTkLabel(text_box, text=title, font=("Segoe UI", 13, "bold"), text_color="#FFFFFF").pack(anchor="w")
            ctk.CTkLabel(text_box, text=room, font=("Segoe UI", 11), text_color=TEXT_MUTED).pack(anchor="w")
            
            ctk.CTkLabel(item, text=in_time, font=("Segoe UI", 11), text_color=color).pack(side="right", padx=10)

        add_schedule(sch_card, "11:00", "AM", "BCA Sem 2", "Room 201", "35m", "#60A5FA")
        add_schedule(sch_card, "01:00", "PM", "Meeting", "Hall", "3h", "#34D399")
        add_schedule(sch_card, "03:00", "PM", "Internal Test", "Lab 1", "5h", "#FBBF24")

        # BOTTOM QUICK ACTIONS
        qa_frame = ctk.CTkFrame(dashboard_scroll, fg_color="transparent")
        qa_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(qa_frame, text="Quick Actions", font=("Segoe UI", 16, "bold"), text_color="#FFFFFF").pack(anchor="w", padx=15, pady=(0, 15))
        
        btn_container = ctk.CTkFrame(qa_frame, fg_color="transparent")
        btn_container.pack(fill="x", padx=15)
        
        def add_qa_btn(parent, icon, text):
            btn = ctk.CTkButton(parent, text=f"{icon}   {text}", height=45, fg_color="#1E293B", hover_color="#334155", 
                                border_width=1, border_color="#334155", text_color="#F8FAFC", font=("Segoe UI", 14), corner_radius=10)
            btn.pack(side="left", padx=(0, 15))
            
        add_qa_btn(btn_container, "👤", "Add Student")
        add_qa_btn(btn_container, "👨‍🏫", "Add Faculty")
        add_qa_btn(btn_container, "📖", "Add Course")
        add_qa_btn(btn_container, "₹", "Collect Fees")

    def load_module(self, module_title):
        self.highlight_sidebar(module_title)
        self.clear_main_container()
        
        config = self.modules[module_title]
        table_name = config["table"]
        display_cols = config["disp"]
        db_cols = config["db"]
        
        self.header_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        
        title_block = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        title_block.pack(side="left", anchor="w")
        self.lbl_title = ctk.CTkLabel(title_block, text=f"{module_title} Database", font=("Segoe UI Black", 28), text_color=TEXT_MAIN)
        self.lbl_title.pack(anchor="w")
        
        self.actions_frame = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.actions_frame.pack(side="left", padx=30, pady=(5, 0))

        ctk.CTkButton(self.actions_frame, text="➕ Add Entry", fg_color=BTN_SAVE, hover_color="#047857", height=38, corner_radius=8, font=("Segoe UI", 13, "bold"), command=lambda: self.switch_to_form("add", module_title)).pack(side="left", padx=5)
        ctk.CTkButton(self.actions_frame, text="📝 Edit Row", fg_color=BTN_UPDATE, hover_color="#B45309", height=38, corner_radius=8, font=("Segoe UI", 13, "bold"), command=lambda: self.switch_to_form("update", module_title)).pack(side="left", padx=5)
        ctk.CTkButton(self.actions_frame, text="✖ Delete Row", fg_color=BTN_DELETE, hover_color="#BE123C", height=38, corner_radius=8, font=("Segoe UI", 13, "bold"), command=lambda: self.delete_record(module_title)).pack(side="left", padx=5)

        self.search_entry = ctk.CTkEntry(self.header_frame, placeholder_text=f"🔍  Quick Search...", width=260, height=38, corner_radius=8, border_color=CARD_BG, fg_color=SIDEBAR_BG)
        self.search_entry.pack(side="right", pady=(5, 0))

        self.table_frame = ctk.CTkFrame(self.main_container, fg_color=SIDEBAR_BG, corner_radius=15)
        self.form_frame = ctk.CTkFrame(self.main_container, fg_color=SIDEBAR_BG, corner_radius=15)
        
        self.table_frame.grid(row=1, column=0, sticky="nsew")

        tree_scroll_y = ttk.Scrollbar(self.table_frame)
        tree_scroll_y.pack(side="right", fill="y", pady=10, padx=5)
        tree_scroll_x = ttk.Scrollbar(self.table_frame, orient="horizontal")
        tree_scroll_x.pack(side="bottom", fill="x", padx=10, pady=5)

        self.tree = ttk.Treeview(self.table_frame, columns=display_cols, show="headings", yscrollcommand=tree_scroll_y.set, xscrollcommand=tree_scroll_x.set)
        tree_scroll_y.config(command=self.tree.yview)
        tree_scroll_x.config(command=self.tree.xview)

        for col in display_cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=160, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=15, pady=15)

        def search_records(event=None):
            term = self.search_entry.get().lower()
            for item in self.tree.get_children(): self.tree.delete(item)
            try:
                cursor.execute(f"SELECT {','.join(db_cols)} FROM {table_name}")
                for row in cursor.fetchall():
                    if any(term in str(val).lower() for val in row): 
                        self.tree.insert("", "end", values=row)
            except Exception: pass
                
        self.search_entry.bind("<KeyRelease>", search_records)
        self.refresh_data(module_title)

    def refresh_data(self, module_title):
        config = self.modules[module_title]
        for item in self.tree.get_children(): self.tree.delete(item)
        try:
            cursor.execute(f"SELECT {','.join(config['db'])} FROM {config['table']}")
            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)
        except Exception as e:
            print("DB Error:", e)

    def switch_to_table(self):
        self.form_frame.grid_forget()
        self.table_frame.grid(row=1, column=0, sticky="nsew")
        self.actions_frame.pack(side="left", padx=30, pady=(5, 0))  
        self.search_entry.pack(side="right", pady=(5, 0))           
        self.lbl_title.configure(text=self.current_module + " Database")

    def switch_to_form(self, action, module_title):
        self.current_module = module_title
        config = self.modules[module_title]
        selected_item = self.tree.focus()
        
        if action == "update" and not selected_item:
            messagebox.showwarning("Warning", "Please select a record from the table first to update!")
            return

        self.table_frame.grid_forget()
        self.actions_frame.pack_forget()
        self.search_entry.pack_forget()
        
        self.form_frame.grid(row=1, column=0, sticky="nsew")
        self.lbl_title.configure(text=f"Manage {module_title} Details")

        for widget in self.form_frame.winfo_children():
            widget.destroy()

        top_bar = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        top_bar.pack(side="top", fill="x", padx=30, pady=20)
        
        ctk.CTkButton(top_bar, text="⬅  Back to Directory", fg_color=CARD_BG, hover_color=BG_MAIN, height=35, font=("Segoe UI", 12, "bold"), command=self.switch_to_table).pack(side="left")

        footer_bar = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        footer_bar.pack(side="bottom", fill="x", padx=40, pady=30)
        
        scroll = ctk.CTkScrollableFrame(self.form_frame, fg_color="transparent")
        scroll.pack(side="top", fill="both", expand=True, padx=40, pady=10)

        entries = []
        values = self.tree.item(selected_item, 'values') if action == "update" else []

        for i, col in enumerate(config["disp"]):
            grid_row = i // 2
            grid_col = i % 2
            
            cell = ctk.CTkFrame(scroll, fg_color="transparent")
            cell.grid(row=grid_row, column=grid_col, padx=25, pady=12, sticky="ew")
            scroll.grid_columnconfigure(grid_col, weight=1)
            
            ctk.CTkLabel(cell, text=col, font=("Segoe UI", 13, "bold"), text_color=TEXT_MUTED).pack(anchor="w", pady=(0, 6))
            
            state = "normal"
            if action == "update" and i == config["target"]:
                state = "disabled"
                
            entry = ctk.CTkEntry(cell, height=42, corner_radius=8, border_width=1, border_color=CARD_BG, fg_color=BG_MAIN, state=state, font=("Segoe UI", 14), text_color=TEXT_MAIN)
            entry.pack(fill="x")
            
            if action == "update":
                entry.configure(state="normal")
                entry.insert(0, str(values[i]))
                if i == config["target"]: 
                    entry.configure(state="disabled", fg_color=CARD_BG)
                
            entries.append(entry)

        def submit_data():
            try:
                new_vals = [e.get() for e in entries]
                if not new_vals[0]:
                    messagebox.showerror("Error", "Required fields cannot be left empty!")
                    return

                if action == "add":
                    placeholders = ",".join(["%s"] * len(config["db"]))
                    query = f"INSERT INTO {config['table']} ({','.join(config['db'])}) VALUES ({placeholders})"
                    cursor.execute(query, tuple(new_vals))
                
                elif action == "update":
                    set_query = ", ".join([f"{col}=%s" for col in config["db"]])
                    target_val = values[config["target"]]
                    target_col = config["db"][config["target"]]
                    
                    query = f"UPDATE {config['table']} SET {set_query} WHERE {target_col}=%s"
                    cursor.execute(query, tuple(new_vals) + (target_val,))

                con.commit()
                messagebox.showinfo("Success", "Data Saved Successfully!")
                self.refresh_data(module_title)
                self.switch_to_table()

            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        btn_text = "💾 Save Record" if action == "add" else "💾 Update Record"
        
        btn_save = ctk.CTkButton(
            footer_bar, text=btn_text, height=45, width=180, fg_color=BTN_SAVE, 
            hover_color="#059669", font=("Segoe UI", 15, "bold"), corner_radius=8, command=submit_data
        )
        btn_save.pack(side="right", padx=(15, 0))

        btn_cancel = ctk.CTkButton(
            footer_bar, text="❌ Cancel", height=45, width=140, fg_color="#475569", 
            hover_color="#334155", font=("Segoe UI", 15, "bold"), corner_radius=8, command=self.switch_to_table
        )
        btn_cancel.pack(side="right")

    def delete_record(self, module_title):
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a record from the table first to delete!")
            return

        values = self.tree.item(selected_item, 'values')
        config = self.modules[module_title]
        target_val = values[config["target"]]
        target_col = config["db"][config["target"]]

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete ({target_val})? This action is permanent."):
            try:
                query = f"DELETE FROM {config['table']} WHERE {target_col}=%s"
                cursor.execute(query, (target_val,))
                con.commit()
                messagebox.showinfo("Success", "Record deleted successfully.")
                self.refresh_data(module_title)
            except Exception as e:
                messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    app = CollegeManagementApp()
    app.mainloop()