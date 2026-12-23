LESSON_SECTIONS = [
    {
        "title": "1. Present Simple",
        "body": (
            "Untuk kebiasaan, rutinitas, dan fakta umum. Gunakan kata kerja "
            "dasar; tambahkan -s atau -es untuk he, she, dan it. Untuk "
            "pertanyaan gunakan do/does.\n\n"
            "Pola: Subject + verb (s/es)\n"
            "Mia works at a bank. (Mia bekerja di bank.)\n"
            "Water boils at 100°C. (Air mendidih pada 100°C.)\n"
            "Does he work here? (Apakah dia bekerja di sini?)"
        ),
    },
    {
        "title": "2. Present Continuous",
        "body": (
            "Untuk kegiatan yang sedang berlangsung sekarang atau situasi "
            "sementara. Gunakan am/is/are + verb-ing.\n\n"
            "Pola: Subject + am/is/are + verb-ing\n"
            "I am cooking dinner now. (Saya sedang memasak makan malam.)\n"
            "They are staying with us this week. "
            "(Mereka tinggal bersama kami minggu ini.)"
        ),
    },
    {
        "title": "3. Present Perfect",
        "body": (
            "Untuk pengalaman atau kejadian yang sudah terjadi dan masih "
            "berhubungan dengan sekarang. Sering digunakan dengan already, "
            "yet, just, ever, atau so far. Gunakan have/has + past participle "
            "(verb 3).\n\n"
            "Pola: Subject + have/has + verb 3\n"
            "We have finished the report. (Kami sudah menyelesaikan laporan.)\n"
            "She has visited Bali twice. (Dia sudah mengunjungi Bali dua kali.)"
        ),
    },
    {
        "title": "4. Present Perfect Continuous",
        "body": (
            "Untuk kegiatan yang dimulai di masa lalu dan masih berlangsung; "
            "menekankan durasi. Gunakan have/has been + verb-ing. For "
            "menunjukkan durasi; since menunjukkan titik awal.\n\n"
            "Pola: Subject + have/has been + verb-ing\n"
            "I have been studying for two hours. "
            "(Saya sudah belajar selama dua jam.)\n"
            "He has been working here since June. "
            "(Dia sudah bekerja di sini sejak Juni.)"
        ),
    },
    {
        "title": "Catatan penting",
        "body": (
            "Kata kerja stative seperti know, believe, dan own biasanya tidak "
            "dipakai dalam bentuk continuous. Contoh: I have known her for "
            "years, bukan I have been knowing her. Beberapa kalimat dapat "
            "memiliki lebih dari satu bentuk yang benar; latihan menerima "
            "variasi yang dicantumkan."
        ),
    },
]


EXERCISES = [
    {
        "prompt": "Mia ___ for a bank since 2022. (work)",
        "answer": "has worked",
        "accepted_answers": ("has worked", "has been working"),
        "explanation": "Since 2022 menunjukkan keadaan yang dimulai dahulu dan masih berlangsung.",
    },
    {
        "prompt": "Water ___ at 100°C. (boil)",
        "answer": "boils",
        "accepted_answers": ("boils",),
        "explanation": "Fakta umum memakai present simple; water dianggap it.",
    },
    {
        "prompt": "I ___ to four client meetings this week. (attend)",
        "answer": "have attended",
        "accepted_answers": ("have attended",),
        "explanation": "Have + verb 3 menunjukkan hasil sampai saat ini.",
    },
    {
        "prompt": "They ___ for the bus for 30 minutes. (wait)",
        "answer": "have been waiting",
        "accepted_answers": ("have been waiting",),
        "explanation": "Kegiatan berlangsung selama durasi tertentu: have been + verb-ing.",
    },
    {
        "prompt": "___ you usually ___ your emails before lunch? (check)",
        "answer": "do check",
        "accepted_answers": ("do check",),
        "explanation": "Pertanyaan kebiasaan menggunakan do + subject + kata kerja dasar.",
    },
    {
        "prompt": "Sorry, I ___ dinner right now. (cook)",
        "answer": "am cooking",
        "accepted_answers": ("am cooking",),
        "explanation": "Right now menandakan kegiatan yang sedang berlangsung.",
    },
    {
        "prompt": "Our teacher ___ three chapters so far this term. (cover)",
        "answer": "has covered",
        "accepted_answers": ("has covered",),
        "explanation": "So far menghubungkan hasil sampai saat ini; teacher memakai has.",
    },
    {
        "prompt": "The company ___ on this project since March. (work)",
        "answer": "has been working",
        "accepted_answers": ("has been working", "has worked"),
        "explanation": "Since March menunjukkan durasi pekerjaan yang masih berlangsung.",
    },
    {
        "prompt": "Why ___ the dog ___ at the window? (bark)",
        "answer": "is barking",
        "accepted_answers": ("is barking",),
        "explanation": "Untuk kegiatan yang sedang terjadi gunakan is + verb-ing.",
    },
    {
        "prompt": "He ___ coffee since 2021. (not drink)",
        "answer": "hasn't drunk",
        "accepted_answers": ("hasn't drunk", "has not drunk"),
        "explanation": "Present perfect negatif: has not + past participle (drunk).",
    },
]
