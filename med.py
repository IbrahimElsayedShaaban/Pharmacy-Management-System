from tkinter import *
from PIL import Image, ImageTk
import os
import random
from tkinter import ttk, messagebox
import sqlite3

DB_PATH = r".\pharmacy.db"

# Medical / Pharmacy Clean Palette
BG_MAIN = "#EEF2F6"
BG_PANEL = "#FFFFFF"
BG_HEADER = "#0F4C81"
BG_ACCENT = "#1D6FA5"
BG_ACCENT_HOVER = "#155782"
BG_DANGER = "#C0392B"
BG_DANGER_HOVER = "#992D22"
BG_SUCCESS = "#1E8449"
BG_SUCCESS_HOVER = "#166537"
BG_NEUTRAL = "#34495E"
BG_NEUTRAL_HOVER = "#233140"
FG_DARK = "#1E293B"
BORDER_COLOR = "#CBD5E1"

INITIAL_MEDICINES = [
    (
        "001",
        "Sigma Pharmaceutical",
        "Tablet",
        "congstal",
        "LOT-CONG-101",
        "2025-01-10",
        "2028-01-10",
        "Cold and sinus congestion relief",
        "Drowsiness, dry mouth, mild headache",
        "Avoid driving if drowsy; consult doctor in hypertension",
        "1 tablet every 8 hours",
        "35.00",
        "120",
    ),
    (
        "002",
        "Eva Pharma",
        "Tablet",
        "posten",
        "LOT-POST-202",
        "2025-02-15",
        "2027-08-15",
        "Pain relief and anti-inflammatory support",
        "Mild stomach upset, nausea",
        "Take after food; avoid in active peptic ulcer",
        "1 tablet twice daily after meals",
        "48.00",
        "85",
    ),
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS pharma (
            REF_NO TEXT PRIMARY KEY,
            COMPANY_NAME TEXT,
            TYPE_OF_MED TEXT,
            MED_NAME TEXT,
            LOT_NO TEXT,
            ISSUE_DT TEXT,
            EXP_DT TEXT,
            USES TEXT,
            SIDE_EFFECT TEXT,
            PRECAUTION TEXT,
            DOSAGE TEXT,
            PRICE TEXT,
            QUANTITY TEXT
        )
    """)
    conn.commit()
    return conn


def seed_initial_medicines():
    conn = get_connection()
    cur = conn.cursor()
    for med in INITIAL_MEDICINES:
        ref_no = med[0]
        cur.execute("SELECT REF_NO FROM pharma WHERE REF_NO=?", (ref_no,))
        if cur.fetchone():
            cur.execute(
                """UPDATE pharma SET
                    COMPANY_NAME=?, TYPE_OF_MED=?, MED_NAME=?, LOT_NO=?,
                    ISSUE_DT=?, EXP_DT=?, USES=?, SIDE_EFFECT=?, PRECAUTION=?,
                    DOSAGE=?, PRICE=?, QUANTITY=?
                WHERE REF_NO=?""",
                (*med[1:13], ref_no),
            )
        else:
            cur.execute(
                """INSERT INTO pharma(
                    REF_NO, COMPANY_NAME, TYPE_OF_MED, MED_NAME, LOT_NO,
                    ISSUE_DT, EXP_DT, USES, SIDE_EFFECT, PRECAUTION,
                    DOSAGE, PRICE, QUANTITY
                ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                med,
            )
    conn.commit()
    conn.close()


def load_photo(path, size=None):
    if not os.path.exists(path):
        return None
    try:
        img = Image.open(path)
        if size:
            img = img.resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception:
        return None


def clean_val(val):
    if val is None:
        return ""
    s = str(val).strip()
    return "" if s.lower() == "none" else s


class Pharmacy:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry("1350x800+0+0")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_MAIN)

        ico_path = r".\image\doc.ico"
        if os.path.exists(ico_path):
            try:
                self.root.iconbitmap(ico_path)
            except Exception:
                pass

        seed_initial_medicines()
        self.setup_styles()

        ##### ADDMED VARIABLE ######
        self.ref_variable = StringVar()
        self.addmed_variable = StringVar()

        ########## MEDICINE DEPARTMENT VARIABLE #######
        self.refno_var = StringVar()
        self.companyname_var = StringVar()
        self.typemed_var = StringVar()
        self.medicine_var = StringVar()
        self.lotno_var = StringVar()
        self.issuedt_var = StringVar()
        self.expdt_var = StringVar()
        self.uses_var = StringVar()
        self.sideeffect_var = StringVar()
        self.warning_var = StringVar()
        self.dosage_var = StringVar()
        self.price_var = StringVar()
        self.quantity_var = StringVar()

        self.search_by = StringVar()
        self.search_txt = StringVar()

        ######## title animation #########
        self.txt = "EBRAHEM PHARMACY"
        self.count = 0
        self.text = ""
        self.color = ["#FFFFFF", "#E0F2FE", "#BAE6FD"]
        self.heading = Label(
            self.root,
            text=self.txt,
            font=("Segoe UI", 24, "bold"),
            bg=BG_HEADER,
            fg="#FFFFFF",
            bd=0,
            pady=8,
        )
        self.heading.pack(side=TOP, fill=X)
        self.slider()
        self.heading_color()

        ######### pharmacy logo label #######
        self.photoimg1 = load_photo(r".\image\new.png", (62, 42))
        if self.photoimg1:
            b1 = Button(
                self.root,
                image=self.photoimg1,
                borderwidth=0,
                bg=BG_HEADER,
                activebackground=BG_HEADER,
                cursor="hand2",
            )
        else:
            b1 = Button(
                self.root,
                text="RX",
                font=("Segoe UI", 12, "bold"),
                borderwidth=0,
                bg=BG_ACCENT,
                fg="#FFFFFF",
                padx=8,
                pady=4,
            )
        b1.place(x=16, y=8)

        ###### Top Frame #####
        topframe = Frame(self.root, bg=BG_MAIN, padx=12, pady=6)
        topframe.place(x=0, y=58, width=1350, height=392)

        ######## down button frame #######
        down_buttonframe = Frame(
            self.root,
            bg=BG_PANEL,
            bd=1,
            relief=SOLID,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        down_buttonframe.place(x=12, y=454, width=1326, height=58)

        ###### all main action buttons ######
        add_button = Button(
            down_buttonframe,
            text="Add Medicine",
            command=self.addmedicine,
            font=("Segoe UI", 10, "bold"),
            width=13,
            fg="#FFFFFF",
            bg=BG_SUCCESS,
            activebackground=BG_SUCCESS_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=6,
            cursor="hand2",
        )
        add_button.grid(row=0, column=0, padx=(0, 6))

        update_button = Button(
            down_buttonframe,
            command=self.update_new,
            text="Update",
            font=("Segoe UI", 10, "bold"),
            width=11,
            fg="#FFFFFF",
            bg=BG_ACCENT,
            activebackground=BG_ACCENT_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=6,
            cursor="hand2",
        )
        update_button.grid(row=0, column=1, padx=6)

        delete_button = Button(
            down_buttonframe,
            text="Delete",
            command=self.delete_new,
            font=("Segoe UI", 10, "bold"),
            width=11,
            fg="#FFFFFF",
            bg=BG_DANGER,
            activebackground=BG_DANGER_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=6,
            cursor="hand2",
        )
        delete_button.grid(row=0, column=2, padx=6)

        reset_button = Button(
            down_buttonframe,
            text="Reset",
            command=self.clear_new,
            font=("Segoe UI", 10, "bold"),
            width=10,
            fg="#FFFFFF",
            bg=BG_NEUTRAL,
            activebackground=BG_NEUTRAL_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=6,
            cursor="hand2",
        )
        reset_button.grid(row=0, column=3, padx=6)

        exit_button = Button(
            down_buttonframe,
            command=self.root.quit,
            text="Exit",
            font=("Segoe UI", 10, "bold"),
            width=9,
            fg=FG_DARK,
            bg="#E2E8F0",
            activebackground="#CBD5E1",
            activeforeground=FG_DARK,
            bd=0,
            pady=6,
            cursor="hand2",
        )
        exit_button.grid(row=0, column=4, padx=(6, 18))

        search_by = Label(
            down_buttonframe,
            text="Search By:",
            font=("Segoe UI", 11, "bold"),
            fg=FG_DARK,
            bg=BG_PANEL,
        )
        search_by.grid(row=0, column=5, padx=(0, 6))

        self.search_combo = ttk.Combobox(
            down_buttonframe,
            width=14,
            font=("Segoe UI", 10),
            state="readonly",
            textvariable=self.search_by,
        )
        self.search_combo["values"] = ("Select Option", "Ref No.", "Medicine Name")
        self.search_combo.grid(row=0, column=6, padx=4)
        self.search_combo.current(0)

        entry_button = Entry(
            down_buttonframe,
            font=("Segoe UI", 10),
            fg=FG_DARK,
            bg="#F8FAFC",
            bd=1,
            relief=SOLID,
            width=16,
            textvariable=self.search_txt,
        )
        entry_button.grid(row=0, column=7, padx=6, ipady=4)

        search_button = Button(
            down_buttonframe,
            text="Search",
            font=("Segoe UI", 10, "bold"),
            width=10,
            fg="#FFFFFF",
            bg=BG_ACCENT,
            activebackground=BG_ACCENT_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=6,
            cursor="hand2",
            command=self.search_data,
        )
        search_button.grid(row=0, column=8, padx=6)

        show_button = Button(
            down_buttonframe,
            text="Show All",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg=BG_NEUTRAL,
            activebackground=BG_NEUTRAL_HOVER,
            activeforeground="#FFFFFF",
            width=10,
            bd=0,
            pady=6,
            cursor="hand2",
            command=self.fetch_new,
        )
        show_button.grid(row=0, column=9, padx=(6, 0))

        ######## left small frame #######
        left_smallframe = LabelFrame(
            topframe,
            bg=BG_PANEL,
            bd=1,
            relief=SOLID,
            padx=14,
            pady=10,
            text="Medicine Information",
            font=("Segoe UI", 11, "bold"),
            fg=BG_HEADER,
        )
        left_smallframe.place(x=0, y=0, width=834, height=380)

        entry_style = {
            "font": ("Segoe UI", 10),
            "fg": FG_DARK,
            "bg": "#F8FAFC",
            "bd": 1,
            "relief": SOLID,
        }
        label_style = {
            "font": ("Segoe UI", 10, "bold"),
            "fg": FG_DARK,
            "bg": BG_PANEL,
            "pady": 4,
        }

        # Column 0 & 1 (Fields 1 to 10)
        Label(left_smallframe, text="Reference No. :", **label_style).grid(row=0, column=0, sticky=W)
        self.ref_combo = ttk.Combobox(
            left_smallframe, textvariable=self.refno_var, width=22, font=("Segoe UI", 10), state="normal"
        )
        self.ref_combo.grid(row=0, column=1, padx=(6, 16), pady=3)
        self.ref_combo.bind("<<ComboboxSelected>>", self.on_ref_selected)

        Label(left_smallframe, text="Company Name :", **label_style).grid(row=1, column=0, sticky=W)
        self.company_entry = Entry(left_smallframe, textvariable=self.companyname_var, width=24, **entry_style)
        self.company_entry.grid(row=1, column=1, padx=(6, 16), pady=3, ipady=2)

        Label(left_smallframe, text="Type Of Medicine :", **label_style).grid(row=2, column=0, sticky=W)
        self.type_combo = ttk.Combobox(
            left_smallframe, textvariable=self.typemed_var, width=22, font=("Segoe UI", 10), state="normal"
        )
        self.type_combo["values"] = (
            "Select",
            "Tablet",
            "Capsule",
            "Syrup",
            "Injection",
            "Cream / Ointment",
            "Drops",
            "Inhaler",
            "Suppository",
        )
        self.type_combo.grid(row=2, column=1, padx=(6, 16), pady=3)
        self.type_combo.current(0)

        Label(left_smallframe, text="Medicine Name :", **label_style).grid(row=3, column=0, sticky=W)
        self.medname_combo = ttk.Combobox(
            left_smallframe, textvariable=self.medicine_var, width=22, font=("Segoe UI", 10), state="normal"
        )
        self.medname_combo.grid(row=3, column=1, padx=(6, 16), pady=3)

        self.refresh_med_combos()

        Label(left_smallframe, text="Lot No. :", **label_style).grid(row=4, column=0, sticky=W)
        self.lot_entry = Entry(left_smallframe, textvariable=self.lotno_var, width=24, **entry_style)
        self.lot_entry.grid(row=4, column=1, padx=(6, 16), pady=3, ipady=2)

        Label(left_smallframe, text="Issue Date :", **label_style).grid(row=5, column=0, sticky=W)
        self.issue_entry = Entry(left_smallframe, textvariable=self.issuedt_var, width=24, **entry_style)
        self.issue_entry.grid(row=5, column=1, padx=(6, 16), pady=3, ipady=2)

        Label(left_smallframe, text="Expiry Date :", **label_style).grid(row=6, column=0, sticky=W)
        self.exp_entry = Entry(left_smallframe, textvariable=self.expdt_var, width=24, **entry_style)
        self.exp_entry.grid(row=6, column=1, padx=(6, 16), pady=3, ipady=2)

        Label(left_smallframe, text="Uses :", **label_style).grid(row=7, column=0, sticky=W)
        self.use_entry = Entry(left_smallframe, textvariable=self.uses_var, width=24, **entry_style)
        self.use_entry.grid(row=7, column=1, padx=(6, 16), pady=3, ipady=2)

        Label(left_smallframe, text="Side Effect :", **label_style).grid(row=8, column=0, sticky=W)
        self.sideeffect_entry = Entry(left_smallframe, textvariable=self.sideeffect_var, width=24, **entry_style)
        self.sideeffect_entry.grid(row=8, column=1, padx=(6, 16), pady=3, ipady=2)

        Label(left_smallframe, text="Prec & Warning :", **label_style).grid(row=9, column=0, sticky=W)
        self.warn_entry = Entry(left_smallframe, textvariable=self.warning_var, width=24, **entry_style)
        self.warn_entry.grid(row=9, column=1, padx=(6, 16), pady=3, ipady=2)

        # Column 2 & 3 (Fields 11 to 13 + banner + images)
        Label(left_smallframe, text="Dosage :", **label_style).grid(row=0, column=2, sticky=W)
        self.dosage_entry = Entry(left_smallframe, textvariable=self.dosage_var, width=22, **entry_style)
        self.dosage_entry.grid(row=0, column=3, padx=(6, 0), pady=3, ipady=2)

        Label(left_smallframe, text="Tablet Price :", **label_style).grid(row=1, column=2, sticky=W)
        self.price_entry = Entry(left_smallframe, textvariable=self.price_var, width=22, **entry_style)
        self.price_entry.grid(row=1, column=3, padx=(6, 0), pady=3, ipady=2)

        Label(left_smallframe, text="Tablet Quantity :", **label_style).grid(row=2, column=2, sticky=W)
        self.qt_entry = Entry(left_smallframe, textvariable=self.quantity_var, width=22, **entry_style)
        self.qt_entry.grid(row=2, column=3, padx=(6, 0), pady=3, ipady=2)

        save_bgg = Label(
            left_smallframe,
            text="Stay Home • Stay Safe • Health Care First",
            font=("Segoe UI", 10, "bold"),
            bg="#E0F2FE",
            fg=BG_HEADER,
            pady=6,
        )
        save_bgg.place(x=395, y=126, width=404)

        self.bg = load_photo(r".\image\med.jpg", (196, 156))
        if self.bg:
            lbl_bg = Label(left_smallframe, image=self.bg, bg=BG_PANEL, bd=1, relief=SOLID)
            lbl_bg.place(x=395, y=166, width=196, height=156)

        self.bgg = load_photo(r".\image\medi.jpg", (196, 156))
        if self.bgg:
            lbl_bgg = Label(left_smallframe, image=self.bgg, bg=BG_PANEL, bd=1, relief=SOLID)
            lbl_bgg.place(x=603, y=166, width=196, height=156)

        ############ right frame #########
        right_frame = LabelFrame(
            topframe,
            bg=BG_PANEL,
            bd=1,
            relief=SOLID,
            padx=10,
            pady=8,
            text="New Medicine Add Department",
            font=("Segoe UI", 11, "bold"),
            fg=BG_HEADER,
        )
        right_frame.place(x=844, y=0, width=482, height=380)

        self.bg1 = load_photo(r".\image\co.jpg", (222, 102))
        if self.bg1:
            lbl_bg1 = Label(right_frame, image=self.bg1, bg=BG_PANEL, bd=1, relief=SOLID)
            lbl_bg1.place(x=10, y=6, width=222, height=102)

        self.bg2 = load_photo(r".\image\inject.jpg", (222, 138))
        if self.bg2:
            lbl_bg2 = Label(right_frame, image=self.bg2, bg=BG_PANEL, bd=1, relief=SOLID)
            lbl_bg2.place(x=240, y=6, width=222, height=138)

        no_label = Label(
            right_frame,
            text="Reference No:",
            font=("Segoe UI", 10, "bold"),
            bg=BG_PANEL,
            fg=FG_DARK,
        )
        no_label.place(x=10, y=114)

        self.no_entry = Entry(
            right_frame,
            textvariable=self.ref_variable,
            width=15,
            font=("Segoe UI", 10),
            fg=FG_DARK,
            bg="#F8FAFC",
            bd=1,
            relief=SOLID,
        )
        self.no_entry.place(x=112, y=114, width=130, height=24)

        med_label = Label(
            right_frame,
            text="Med. Name:",
            font=("Segoe UI", 10, "bold"),
            bg=BG_PANEL,
            fg=FG_DARK,
        )
        med_label.place(x=10, y=144)

        self.med_entry = Entry(
            right_frame,
            textvariable=self.addmed_variable,
            width=15,
            font=("Segoe UI", 10),
            fg=FG_DARK,
            bg="#F8FAFC",
            bd=1,
            relief=SOLID,
        )
        self.med_entry.place(x=112, y=144, width=130, height=24)

        #### right small button panel #####
        newframe = Frame(right_frame, bg="#F8FAFC", bd=1, relief=SOLID, padx=6, pady=6)
        newframe.place(x=312, y=176, width=150, height=166)

        Button(
            newframe,
            text="Add",
            font=("Segoe UI", 10, "bold"),
            width=14,
            fg="#FFFFFF",
            bg=BG_SUCCESS,
            activebackground=BG_SUCCESS_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=5,
            cursor="hand2",
            command=self.AddMed,
        ).pack(pady=3)

        Button(
            newframe,
            text="Update",
            font=("Segoe UI", 10, "bold"),
            width=14,
            fg="#FFFFFF",
            bg=BG_ACCENT,
            activebackground=BG_ACCENT_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=5,
            cursor="hand2",
            command=self.Update_med,
        ).pack(pady=3)

        Button(
            newframe,
            text="Delete",
            font=("Segoe UI", 10, "bold"),
            width=14,
            fg="#FFFFFF",
            bg=BG_DANGER,
            activebackground=BG_DANGER_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            pady=5,
            cursor="hand2",
            command=self.Delete_med,
        ).pack(pady=3)

        Button(
            newframe,
            text="Clear",
            font=("Segoe UI", 10, "bold"),
            width=14,
            fg=FG_DARK,
            bg="#E2E8F0",
            activebackground="#CBD5E1",
            activeforeground=FG_DARK,
            bd=0,
            pady=5,
            cursor="hand2",
            command=self.clear_med,
        ).pack(pady=3)

        ##### side table frame in right frame ####
        side_frame = Frame(right_frame, bd=1, relief=SOLID, bg=BG_PANEL)
        side_frame.place(x=10, y=176, width=292, height=166)

        sc_x = ttk.Scrollbar(side_frame, orient=HORIZONTAL)
        sc_y = ttk.Scrollbar(side_frame, orient=VERTICAL)
        self.medicine_table = ttk.Treeview(
            side_frame,
            column=("ref", "medname"),
            xscrollcommand=sc_x.set,
            yscrollcommand=sc_y.set,
        )

        sc_x.pack(side=BOTTOM, fill=X)
        sc_y.pack(side=RIGHT, fill=Y)

        sc_x.config(command=self.medicine_table.xview)
        sc_y.config(command=self.medicine_table.yview)

        self.medicine_table.heading("ref", text="Ref No.")
        self.medicine_table.heading("medname", text="Medicine Name")

        self.medicine_table["show"] = "headings"
        self.medicine_table.pack(fill=BOTH, expand=1)

        self.medicine_table.column("ref", width=85, anchor=CENTER)
        self.medicine_table.column("medname", width=180, anchor=W)

        self.medicine_table.bind("<ButtonRelease-1>", self.medget_cursor)
        self.fetch_datamed()

        ######### down frame #######
        down_frame = Frame(self.root, bg=BG_MAIN, padx=12, pady=4)
        down_frame.place(x=0, y=516, width=1350, height=276)

        scroll_frame = Frame(
            down_frame,
            bd=1,
            relief=SOLID,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1,
            bg=BG_PANEL,
        )
        scroll_frame.place(x=0, y=0, width=1326, height=264)

        scroll_x = ttk.Scrollbar(scroll_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(scroll_frame, orient=VERTICAL)
        self.info_table = ttk.Treeview(
            scroll_frame,
            column=(
                "ref no",
                "comp name",
                "type",
                "medi name",
                "lot no",
                "issue",
                "exp",
                "uses",
                "side effect",
                "warning",
                "dosage",
                "price",
                "product",
            ),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.info_table.xview)
        scroll_y.config(command=self.info_table.yview)

        headings = {
            "ref no": "Ref No.",
            "comp name": "Company Name",
            "type": "Type Of Medicine",
            "medi name": "Medicine Name",
            "lot no": "Lot No.",
            "issue": "Issue Date",
            "exp": "Expiry Date",
            "uses": "Uses",
            "side effect": "Side Effects",
            "warning": "Prec & Warning",
            "dosage": "Dosage",
            "price": "Medicine Price",
            "product": "Product Qt.",
        }
        for col, text in headings.items():
            self.info_table.heading(col, text=text)
            self.info_table.column(col, width=115, anchor=W)

        self.info_table["show"] = "headings"
        self.info_table.pack(fill=BOTH, expand=1)

        self.info_table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_new()

    def setup_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Treeview",
            background=BG_PANEL,
            foreground=FG_DARK,
            rowheight=26,
            fieldbackground=BG_PANEL,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Treeview.Heading",
            background="#E2E8F0",
            foreground=FG_DARK,
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )
        style.map(
            "Treeview",
            background=[("selected", BG_ACCENT)],
            foreground=[("selected", "#FFFFFF")],
        )
        style.configure(
            "TCombobox",
            fieldbackground="#F8FAFC",
            background="#E2E8F0",
            foreground=FG_DARK,
        )

    def refresh_med_combos(self):
        conn = get_connection()
        my_cursor = conn.cursor()

        my_cursor.execute("SELECT REF_NO FROM pharma")
        refs = ["Select"] + [clean_val(r[0]) for r in my_cursor.fetchall() if clean_val(r[0])]
        self.ref_combo["values"] = refs
        if not self.refno_var.get() or (self.refno_var.get() != "Select" and self.refno_var.get() not in refs):
            self.ref_combo.current(0)

        my_cursor.execute("SELECT MED_NAME FROM pharma")
        meds = ["Select"] + [clean_val(r[0]) for r in my_cursor.fetchall() if clean_val(r[0])]
        self.medname_combo["values"] = meds
        if not self.medicine_var.get() or (self.medicine_var.get() != "Select" and self.medicine_var.get() not in meds):
            self.medname_combo.current(0)

        conn.close()

    def on_ref_selected(self, event=None):
        ref_val = self.refno_var.get().strip()
        if not ref_val or ref_val == "Select":
            return
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM pharma WHERE REF_NO=?", (ref_val,))
        row = cur.fetchone()
        conn.close()
        if row:
            self.populate_form_from_row(row)

    def populate_form_from_row(self, row):
        vals = [clean_val(x) for x in row]
        while len(vals) < 13:
            vals.append("")
        self.refno_var.set(vals[0] or "Select")
        self.companyname_var.set(vals[1])
        self.typemed_var.set(vals[2] if vals[2] else "Select")
        self.medicine_var.set(vals[3] if vals[3] else "Select")
        self.lotno_var.set(vals[4])
        self.issuedt_var.set(vals[5])
        self.expdt_var.set(vals[6])
        self.uses_var.set(vals[7])
        self.sideeffect_var.set(vals[8])
        self.warning_var.set(vals[9])
        self.dosage_var.set(vals[10])
        self.price_var.set(vals[11])
        self.quantity_var.set(vals[12])

    ####### QUICK REF / MED NAME IN PHARMA #######
    def AddMed(self):
        ref_val = self.ref_variable.get().strip()
        med_val = self.addmed_variable.get().strip()
        if not ref_val or not med_val:
            messagebox.showerror("Error", "Reference No. and Med. Name are required", parent=self.root)
            return

        try:
            conn = get_connection()
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT REF_NO FROM pharma WHERE REF_NO=?", (ref_val,))
            if my_cursor.fetchone():
                my_cursor.execute("UPDATE pharma SET MED_NAME=? WHERE REF_NO=?", (med_val, ref_val))
            else:
                my_cursor.execute(
                    """INSERT INTO pharma(
                        REF_NO, COMPANY_NAME, TYPE_OF_MED, MED_NAME, LOT_NO,
                        ISSUE_DT, EXP_DT, USES, SIDE_EFFECT, PRECAUTION,
                        DOSAGE, PRICE, QUANTITY
                    ) VALUES(?, '', '', ?, '', '', '', '', '', '', '', '', '')""",
                    (ref_val, med_val),
                )
            conn.commit()
            conn.close()
            self.fetch_datamed()
            self.fetch_new()
            self.refresh_med_combos()
            self.clear_med()
            messagebox.showinfo("Success", "Medicine added / updated successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def fetch_datamed(self):
        conn = get_connection()
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT REF_NO, MED_NAME FROM pharma")
        rows = my_cursor.fetchall()
        self.medicine_table.delete(*self.medicine_table.get_children())
        for row in rows:
            self.medicine_table.insert("", END, values=(clean_val(row[0]), clean_val(row[1])))
        conn.close()

    def medget_cursor(self, event=""):
        cursor_row = self.medicine_table.focus()
        if not cursor_row:
            return
        content = self.medicine_table.item(cursor_row)
        row = content.get("values") or []
        if len(row) >= 2:
            self.ref_variable.set(clean_val(row[0]))
            self.addmed_variable.set(clean_val(row[1]))

    def Update_med(self):
        ref_val = self.ref_variable.get().strip()
        med_val = self.addmed_variable.get().strip()
        if not ref_val or not med_val:
            messagebox.showerror("Error", "Ref No. and Med. Name are required", parent=self.root)
            return

        try:
            conn = get_connection()
            my_cursor = conn.cursor()
            my_cursor.execute("UPDATE pharma SET MED_NAME=? WHERE REF_NO=?", (med_val, ref_val))
            conn.commit()
            conn.close()
            self.fetch_datamed()
            self.fetch_new()
            self.refresh_med_combos()
            messagebox.showinfo("Update", "Successfully updated", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def Delete_med(self):
        ref_val = self.ref_variable.get().strip()
        if not ref_val:
            messagebox.showerror("Error", "Ref No. is required", parent=self.root)
            return

        try:
            conn = get_connection()
            my_cursor = conn.cursor()
            my_cursor.execute("DELETE FROM pharma WHERE REF_NO=?", (ref_val,))
            conn.commit()
            conn.close()
            self.fetch_datamed()
            self.fetch_new()
            self.refresh_med_combos()
            self.clear_med()
            messagebox.showinfo("Delete", "Successfully deleted", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def clear_med(self):
        self.ref_variable.set("")
        self.addmed_variable.set("")

    ######## FULL MEDICINE RECORD IN PHARMA #######
    def addmedicine(self):
        ref_val = self.refno_var.get().strip()
        med_val = "" if self.medicine_var.get().strip() == "Select" else self.medicine_var.get().strip()
        type_val = "" if self.typemed_var.get().strip() == "Select" else self.typemed_var.get().strip()

        if not ref_val or ref_val == "Select" or not med_val:
            messagebox.showerror("Error", "Reference No. and Medicine Name are required", parent=self.root)
            return

        values = (
            self.companyname_var.get().strip(),
            type_val,
            med_val,
            self.lotno_var.get().strip(),
            self.issuedt_var.get().strip(),
            self.expdt_var.get().strip(),
            self.uses_var.get().strip(),
            self.sideeffect_var.get().strip(),
            self.warning_var.get().strip(),
            self.dosage_var.get().strip(),
            self.price_var.get().strip(),
            self.quantity_var.get().strip(),
        )

        try:
            conn = get_connection()
            new_cursor = conn.cursor()
            new_cursor.execute("SELECT REF_NO FROM pharma WHERE REF_NO=?", (ref_val,))
            if new_cursor.fetchone():
                new_cursor.execute(
                    """UPDATE pharma SET
                        COMPANY_NAME=?, TYPE_OF_MED=?, MED_NAME=?, LOT_NO=?,
                        ISSUE_DT=?, EXP_DT=?, USES=?, SIDE_EFFECT=?, PRECAUTION=?,
                        DOSAGE=?, PRICE=?, QUANTITY=?
                    WHERE REF_NO=?""",
                    (*values, ref_val),
                )
            else:
                new_cursor.execute(
                    """INSERT INTO pharma(
                        REF_NO, COMPANY_NAME, TYPE_OF_MED, MED_NAME, LOT_NO,
                        ISSUE_DT, EXP_DT, USES, SIDE_EFFECT, PRECAUTION,
                        DOSAGE, PRICE, QUANTITY
                    ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (ref_val, *values),
                )
            conn.commit()
            conn.close()
            self.fetch_new()
            self.fetch_datamed()
            self.refresh_med_combos()
            messagebox.showinfo("Success", "Medicine record saved successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def fetch_new(self):
        conn = get_connection()
        new_cursor = conn.cursor()
        new_cursor.execute("SELECT * FROM pharma")
        rows = new_cursor.fetchall()
        self.info_table.delete(*self.info_table.get_children())
        for row in rows:
            cleaned = [clean_val(col) for col in row]
            self.info_table.insert("", END, values=cleaned)
        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.info_table.focus()
        if not cursor_row:
            return
        content = self.info_table.item(cursor_row)
        row = content.get("values") or []
        if len(row) >= 13:
            self.populate_form_from_row(row)

    def update_new(self):
        ref_val = self.refno_var.get().strip()
        if not ref_val or ref_val == "Select":
            messagebox.showerror("Error", "Please select or enter a Reference No. to update", parent=self.root)
            return

        med_val = "" if self.medicine_var.get().strip() == "Select" else self.medicine_var.get().strip()
        type_val = "" if self.typemed_var.get().strip() == "Select" else self.typemed_var.get().strip()

        try:
            conn = get_connection()
            new_cursor = conn.cursor()
            new_cursor.execute("SELECT REF_NO FROM pharma WHERE REF_NO=?", (ref_val,))
            if not new_cursor.fetchone():
                conn.close()
                messagebox.showerror("Not Found", f"No record found with Reference No. '{ref_val}'", parent=self.root)
                return

            new_cursor.execute(
                """UPDATE pharma SET
                    COMPANY_NAME=?, TYPE_OF_MED=?, MED_NAME=?, LOT_NO=?,
                    ISSUE_DT=?, EXP_DT=?, USES=?, SIDE_EFFECT=?, PRECAUTION=?,
                    DOSAGE=?, PRICE=?, QUANTITY=?
                WHERE REF_NO=?""",
                (
                    self.companyname_var.get().strip(),
                    type_val,
                    med_val,
                    self.lotno_var.get().strip(),
                    self.issuedt_var.get().strip(),
                    self.expdt_var.get().strip(),
                    self.uses_var.get().strip(),
                    self.sideeffect_var.get().strip(),
                    self.warning_var.get().strip(),
                    self.dosage_var.get().strip(),
                    self.price_var.get().strip(),
                    self.quantity_var.get().strip(),
                    ref_val,
                ),
            )
            conn.commit()
            conn.close()
            self.fetch_new()
            self.fetch_datamed()
            self.refresh_med_combos()
            self.clear_new()
            messagebox.showinfo("Success", "Record updated successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def delete_new(self):
        ref_val = self.refno_var.get().strip()
        if not ref_val or ref_val == "Select":
            messagebox.showerror("Error", "Please select a Reference No. to delete", parent=self.root)
            return

        confirm = messagebox.askyesno("Confirm Delete", f"Delete record '{ref_val}'?", parent=self.root)
        if not confirm:
            return

        try:
            conn = get_connection()
            new_cursor = conn.cursor()
            new_cursor.execute("DELETE FROM pharma WHERE REF_NO=?", (ref_val,))
            conn.commit()
            conn.close()
            self.fetch_new()
            self.fetch_datamed()
            self.refresh_med_combos()
            self.clear_new()
            messagebox.showinfo("Delete", "Record deleted successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def clear_new(self):
        self.refno_var.set("Select")
        self.companyname_var.set("")
        self.typemed_var.set("Select")
        self.medicine_var.set("Select")
        self.lotno_var.set("")
        self.issuedt_var.set("")
        self.expdt_var.set("")
        self.uses_var.set("")
        self.sideeffect_var.set("")
        self.warning_var.set("")
        self.dosage_var.set("")
        self.price_var.set("")
        self.quantity_var.set("")
        self.search_txt.set("")

    def search_data(self):
        selected = self.search_combo.get()
        query_val = self.search_txt.get().strip()

        if selected == "Select Option":
            messagebox.showerror("Error", "Please choose a search option", parent=self.root)
            return

        if not query_val:
            messagebox.showerror("Error", "Please enter a value to search", parent=self.root)
            return

        try:
            conn = get_connection()
            new_cursor = conn.cursor()
            if selected == "Ref No.":
                new_cursor.execute("SELECT * FROM pharma WHERE REF_NO LIKE ?", (f"%{query_val}%",))
            else:
                new_cursor.execute("SELECT * FROM pharma WHERE MED_NAME LIKE ?", (f"%{query_val}%",))
            rows = new_cursor.fetchall()
            conn.close()

            self.info_table.delete(*self.info_table.get_children())
            if rows:
                for row in rows:
                    self.info_table.insert("", END, values=[clean_val(col) for col in row])
            else:
                messagebox.showinfo("Not Found", "No matching record found", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def slider(self):
        if self.count >= len(self.txt):
            self.count = -1
            self.text = ""
            self.heading.config(text=self.text)
        else:
            self.text = self.text + self.txt[self.count]
            self.heading.config(text=self.text)
        self.count += 1
        self.heading.after(180, self.slider)

    def heading_color(self):
        fg = random.choice(self.color)
        self.heading.config(fg=fg)
        self.heading.after(350, self.heading_color)


if __name__ == "__main__":
    
    root = Tk()
    obj = Pharmacy(root)
    root.mainloop()
