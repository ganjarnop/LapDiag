
# ==========================================
# MESIN INFERENSI SISTEM PAKAR LAPDIAG
# Metode: Forward Chaining
# ==========================================

# 1. BASIS PENGETAHUAN: DATA GEJALA

SYMPTOMS = {
    "G01": "Laptop tidak bisa menyala",
    "G02": "Laptop sering mati sendiri",
    "G03": "Laptop terasa panas",
    "G04": "Layar laptop hitam",
    "G05": "Laptop berjalan sangat lambat",
    "G06": "Baterai tidak mengisi daya",
    "G07": "Kipas laptop tidak berputar",
    "G08": "Laptop mengeluarkan suara beep",
    "G09": "Laptop sering mengalami blue screen",
    "G10": "Laptop tidak mendeteksi penyimpanan"
}

SYMPTOM_NAMES = SYMPTOMS


# 2. PERTANYAAN KONFIRMASI

CONFIRMATION_QUESTIONS = {
    "G01": [
        "Apakah lampu indikator laptop menyala ketika tombol power ditekan?",
        "Apakah kipas laptop berputar ketika tombol power ditekan?",
        "Apakah lampu indikator charger menyala ketika adaptor dipasang?"
    ],
    "G02": [
        "Apakah laptop pernah mati tiba-tiba ketika digunakan?",
        "Apakah laptop mati sendiri meskipun baterai masih tersedia?"
    ],
    "G03": [
        "Apakah bagian bawah laptop terasa sangat panas?",
        "Apakah kipas berputar sangat kencang ketika laptop panas?"
    ],
    "G04": [
        "Apakah laptop menyala tetapi layar tidak menampilkan gambar?",
        "Apakah terdengar suara startup ketika laptop dinyalakan?",
        "Apakah layar tetap hitam meskipun brightness dinaikkan?"
    ],
    "G05": [
        "Apakah membuka aplikasi membutuhkan waktu lebih lama?",
        "Apakah laptop sering mengalami macet atau not responding?"
    ],
    "G06": [
        "Apakah persentase baterai tidak bertambah ketika charger dipasang?",
        "Apakah lampu indikator pengisian daya tidak menyala?"
    ],
    "G07": [
        "Apakah kipas tidak mengeluarkan suara atau hembusan udara?",
        "Apakah laptop terasa panas meskipun kipas tidak berputar?"
    ],
    "G08": [
        "Apakah terdengar bunyi beep ketika laptop dinyalakan?",
        "Apakah bunyi beep terdengar berulang kali?"
    ],
    "G09": [
        "Apakah layar laptop pernah berubah menjadi biru dan menampilkan pesan error?",
        "Apakah laptop restart sendiri setelah muncul layar biru?"
    ],
    "G10": [
        "Apakah laptop menampilkan pesan No Bootable Device?",
        "Apakah HDD atau SSD tidak muncul di BIOS?",
        "Apakah laptop gagal masuk Windows karena penyimpanan tidak terdeteksi?"
    ]
}


def get_confirmation_questions(symptoms):
    result = {}

    for symptom in symptoms:
        if symptom in CONFIRMATION_QUESTIONS:
            result[symptom] = CONFIRMATION_QUESTIONS[symptom]

    return result


# 3. BASIS PENGETAHUAN: DATA DIAGNOSIS

DIAGNOSES = {
    "K01": {
        "nama": "Kenapa Laptop tidak bisa Menyala?",
        "penyebab": (
            "Laptop tidak dapat menyala. Kemungkinan terdapat "
            "gangguan pada adaptor, baterai, konektor daya, "
            "atau komponen power."
        ),
        "solusi": (
            "Periksa adaptor dan kabel daya, pastikan stopkontak "
            "berfungsi, lalu coba nyalakan laptop menggunakan "
            "adaptor yang sesuai. Jika tetap tidak menyala, "
            "periksakan komponen power ke teknisi."
        )
    },

    "K02": {
        "nama": "Indikasi Overheat atau Panas Berlebih",
        "penyebab": (
            "Laptop sering mati sendiri dan dapat mengalami "
            "peningkatan suhu pada komponen internal. Kondisi ini "
            "dapat disebabkan oleh suhu yang terlalu tinggi atau "
            "sistem pendingin yang kurang optimal."
        ),
        "solusi": (
            "Gunakan laptop pada permukaan yang rata, bersihkan "
            "ventilasi udara, dan hindari penggunaan berat dalam "
            "waktu lama. Periksa sistem pendingin jika masalah berlanjut."
        )
    },

    "K03": {
        "nama": "Gangguan pada Sistem Pendingin Laptop",
        "penyebab": (
            "Sistem pendingin laptop kemungkinan tidak bekerja "
            "secara optimal. Hal ini dapat disebabkan oleh kipas "
            "yang tidak berfungsi, ventilasi udara tersumbat debu, "
            "atau gangguan pada komponen pendingin."
        ),
        "solusi": (
            "Bersihkan ventilasi udara dan kipas laptop dari debu "
            "yang menumpuk. Pastikan kipas dapat berputar dengan normal "
            "dan gunakan laptop pada permukaan yang tidak menghalangi "
            "sirkulasi udara. Jika masalah tetap terjadi, "
            "bawa laptop ke teknisi untuk pemeriksaan lebih lanjut."
        )
    },

    "K04": {
        "nama": "Gangguan Tampilan atau Proses Booting",
        "penyebab": (
            "Layar hitam atau muncul suara beep dapat menjadi "
            "indikasi gangguan pada proses awal laptop, layar, "
            "RAM, atau komponen perangkat keras lainnya."
        ),
        "solusi": (
            "Periksa koneksi layar dan lakukan pemeriksaan RAM "
            "oleh teknisi. Jika terdengar beep, catat pola bunyinya "
            "karena arti kode beep dapat berbeda pada setiap merek laptop."
        )
    },

    "K05": {
        "nama": "Potensi Gangguan Performa atau Penyimpanan",
        "penyebab": (
            "Laptop berjalan lambat atau tidak dapat mendeteksi "
            "media penyimpanan. Kemungkinan terdapat masalah pada "
            "HDD/SSD atau kinerja sistem."
        ),
        "solusi": (
            "Periksa apakah HDD/SSD terdeteksi, pastikan ruang "
            "penyimpanan mencukupi, dan lakukan pemeriksaan kesehatan "
            "media penyimpanan. Cadangkan data penting sebelum "
            "melakukan perbaikan."
        )
    },

    "K06": {
        "nama": "Masalah Pengisian Daya",
        "penyebab": (
            "Baterai tidak mengisi daya. Kemungkinan terdapat "
            "gangguan pada adaptor, kabel, konektor pengisian, "
            "baterai, atau sistem pengelolaan daya."
        ),
        "solusi": (
            "Periksa adaptor dan kabel charger, coba stopkontak lain, "
            "serta periksa kondisi konektor. Jika tetap tidak mengisi, "
            "lakukan pemeriksaan baterai dan jalur pengisian."
        )
    },

    "K07": {
        "nama": "Gangguan Sistem atau Perangkat Keras",
        "penyebab": (
            "Blue screen menunjukkan adanya kegagalan sistem. "
            "Penyebabnya dapat berkaitan dengan driver, sistem operasi, "
            "RAM, atau media penyimpanan."
        ),
        "solusi": (
            "Catat kode error blue screen, periksa pembaruan driver, "
            "dan lakukan pemeriksaan RAM serta penyimpanan. "
            "Cadangkan data penting sebelum melakukan tindakan perbaikan."
        )
    },
    "K08": {
        "nama": "Gangguan Proses Startup",
        "penyebab": "Laptop mendapatkan daya dan kipas berputar, tetapi proses startup tidak berjalan dengan normal.",
        "solusi": "Coba matikan laptop, lepaskan perangkat eksternal, kemudian nyalakan kembali. Jika masih gagal, periksa proses booting dan komponen perangkat keras."
    },
    "K09": {
        "nama": "Gangguan Sistem Daya Internal",
        "penyebab": "Terdapat kemungkinan gangguan pada rangkaian daya atau komponen internal laptop.",
        "solusi": "Periksa kondisi adaptor dan konektor daya. Jika laptop tetap tidak dapat menyala dengan normal, lakukan pemeriksaan oleh teknisi."
    },
    "K10": {
        "nama": "Gangguan Indikator Laptop",
        "penyebab": "Indikator daya tidak menyala meskipun terdapat respons dari kipas laptop.",
        "solusi": "Periksa lampu indikator, konektor, dan rangkaian daya. Mintalah teknisi memeriksa komponen internal jika masalah berlanjut."
    },
    "K11": {
        "nama": "Gangguan Tombol Power atau Rangkaian Daya",
        "penyebab": "Laptop mendapatkan daya dari adaptor, tetapi tidak merespons ketika tombol power ditekan.",
        "solusi": "Periksa tombol power dan konektor daya. Jika tidak berhasil, lakukan pemeriksaan pada rangkaian power."
    },
    "K12": {
        "nama": "Dugaan Gangguan Adaptor atau Konektor Charger",
        "penyebab": "Adaptor, kabel charger, stopkontak, atau konektor pengisian daya mungkin mengalami gangguan.",
        "solusi": "Coba gunakan stopkontak lain dan periksa kabel serta adaptor. Gunakan adaptor yang sesuai dengan spesifikasi laptop."
    },
    "K13": {
        "nama": "Gangguan Suhu atau Sistem Pendinginan",
        "penyebab": "Suhu laptop yang tinggi dapat menyebabkan sistem melakukan shutdown otomatis untuk melindungi komponen.",
        "solusi": "Bersihkan ventilasi udara, gunakan laptop di permukaan datar, dan periksa kipas serta sistem pendinginan."
    },
    "K14": {
        "nama": "Gangguan Daya atau Baterai",
        "penyebab": "Laptop mungkin mengalami gangguan pada baterai, adaptor, atau kestabilan suplai daya.",
        "solusi": "Periksa kondisi baterai dan adaptor. Jika masalah tetap terjadi, lakukan pemeriksaan pada sistem pengisian daya."
    },
    "K15": {
        "nama": "Sistem Pendinginan Bekerja Berat",
        "penyebab": "Kipas bekerja lebih keras untuk menurunkan suhu laptop akibat beban kerja atau sirkulasi udara yang kurang baik.",
        "solusi": "Kurangi aplikasi yang berjalan, bersihkan ventilasi, dan pastikan laptop memiliki sirkulasi udara yang cukup."
    },
    "K16": {
        "nama": "Dugaan Gangguan Sirkulasi Udara",
        "penyebab": "Aliran udara pada laptop kemungkinan terhambat oleh debu atau posisi penggunaan yang kurang tepat.",
        "solusi": "Bersihkan lubang ventilasi dan gunakan laptop di permukaan keras yang tidak menghalangi saluran udara."
    },
    "K17": {
        "nama": "Dugaan Kipas Bekerja Tidak Normal",
        "penyebab": "Kipas mungkin bekerja dengan kecepatan tinggi akibat suhu komponen yang meningkat.",
        "solusi": "Periksa suhu laptop, bersihkan kipas, dan pastikan sistem pendinginan berfungsi dengan baik."
    },
    "K18": {
        "nama": "Gangguan Panel Layar",
        "penyebab": "Panel LCD atau jalur koneksi layar mungkin mengalami gangguan sehingga gambar tidak dapat ditampilkan.",
        "solusi": "Coba hubungkan laptop ke monitor eksternal. Jika monitor eksternal normal, periksa panel layar dan kabel fleksibel."
    },
    "K19": {
        "nama": "Dugaan Pengaturan Tampilan",
        "penyebab": "Pengaturan kecerahan atau konfigurasi tampilan mungkin menyebabkan layar tidak menampilkan gambar dengan normal.",
        "solusi": "Coba naikkan kecerahan layar dan gunakan kombinasi tombol pengaturan display sesuai merek laptop."
    },
    "K20": {
        "nama": "Gangguan Layar atau Grafis",
        "penyebab": "Komponen grafis, driver display, atau koneksi layar mungkin mengalami gangguan.",
        "solusi": "Coba gunakan monitor eksternal dan periksa driver grafis. Jika masalah tetap terjadi, periksa komponen perangkat keras."
    },
    "K21": {
        "nama": "Dugaan Gangguan Tampilan Saat Startup",
        "penyebab": "Laptop mungkin mengalami gangguan ketika proses startup atau inisialisasi tampilan berlangsung.",
        "solusi": "Lepaskan perangkat eksternal, lakukan restart, dan periksa apakah tampilan BIOS dapat muncul."
    },
    "K22": {
        "nama": "Gangguan Performa Sistem",
        "penyebab": "Penggunaan sumber daya yang tinggi atau terlalu banyak aplikasi berjalan dapat menyebabkan laptop menjadi lambat.",
        "solusi": "Tutup aplikasi yang tidak digunakan, periksa penggunaan CPU dan RAM, serta lakukan pemindaian malware."
    },
    "K23": {
        "nama": "Dugaan Keterbatasan Sumber Daya",
        "penyebab": "Kapasitas RAM atau kemampuan prosesor mungkin tidak mencukupi untuk menjalankan aplikasi yang digunakan.",
        "solusi": "Kurangi aplikasi yang berjalan bersamaan dan pertimbangkan peningkatan RAM jika perangkat mendukung."
    },
    "K24": {
        "nama": "Dugaan Gangguan Sistem Operasi",
        "penyebab": "File sistem atau konfigurasi sistem operasi mungkin mengalami masalah sehingga laptop sering macet.",
        "solusi": "Lakukan pembaruan sistem operasi, periksa file sistem, dan pastikan penyimpanan memiliki ruang kosong yang cukup."
    },
    "K25": {
        "nama": "Gangguan Sistem Pengisian Daya",
        "penyebab": "Sistem pengisian daya mungkin mengalami gangguan sehingga baterai tidak menerima pengisian dengan normal.",
        "solusi": "Periksa adaptor, kabel charger, konektor, dan kondisi baterai. Gunakan adaptor sesuai spesifikasi laptop."
    },
    "K26": {
        "nama": "Dugaan Kerusakan Baterai",
        "penyebab": "Baterai mungkin mengalami penurunan kapasitas atau kerusakan sehingga tidak dapat menyimpan daya dengan baik.",
        "solusi": "Periksa kesehatan baterai melalui fitur diagnostik. Jika baterai rusak, pertimbangkan penggantian dengan baterai yang sesuai."
    },
    "K27": {
        "nama": "Gangguan Indikator Pengisian Daya",
        "penyebab": "Lampu indikator pengisian daya atau rangkaian indikator mungkin mengalami gangguan.",
        "solusi": "Periksa apakah baterai benar-benar mengisi melalui sistem operasi. Jika pengisian normal tetapi lampu tidak menyala, periksa indikator."
    },
    "K28": {
        "nama": "Kerusakan Kipas Pendingin",
        "penyebab": "Kipas pendingin mungkin mengalami kerusakan sehingga tidak dapat berputar untuk mengalirkan udara.",
        "solusi": "Matikan laptop dan lakukan pemeriksaan kipas. Jika kipas rusak, mintalah teknisi menggantinya."
    },
    "K29": {
        "nama": "Dugaan Gangguan Motor Kipas",
        "penyebab": "Motor kipas mungkin mengalami gangguan sehingga kipas tidak dapat berputar dengan normal.",
        "solusi": "Periksa kondisi kipas dan konektornya. Jika motor kipas rusak, lakukan penggantian."
    },
    "K30": {
        "nama": "Dugaan Gangguan Sistem Pendinginan",
        "penyebab": "Sistem pendinginan mungkin tidak bekerja secara optimal sehingga suhu laptop meningkat.",
        "solusi": "Periksa kipas, ventilasi, dan heatsink. Bersihkan debu yang menghambat aliran udara."
    },
    "K31": {
        "nama": "Dugaan Kesalahan Perangkat Keras Saat POST",
        "penyebab": "Bunyi beep berulang saat startup dapat menjadi kode peringatan adanya masalah perangkat keras.",
        "solusi": "Catat pola bunyi beep dan cocokkan dengan panduan BIOS atau produsen laptop untuk mengetahui komponen yang bermasalah."
    },
    "K32": {
        "nama": "Dugaan Peringatan Sistem Saat Startup",
        "penyebab": "Bunyi beep tunggal mungkin merupakan kode pemberitahuan atau peringatan saat proses startup.",
        "solusi": "Periksa panduan produsen laptop untuk mengetahui arti bunyi beep berdasarkan model dan jenis BIOS."
    },
    "K33": {
        "nama": "Gangguan Sistem Operasi atau Driver",
        "penyebab": "Driver yang tidak kompatibel atau kerusakan sistem operasi dapat menyebabkan blue screen dan restart otomatis.",
        "solusi": "Perbarui atau pulihkan driver yang bermasalah, periksa kode error blue screen, dan lakukan pembaruan sistem."
    },
    "K34": {
        "nama": "Dugaan Kesalahan Sistem",
        "penyebab": "Blue screen dapat disebabkan oleh kesalahan sistem operasi, driver, atau perangkat keras.",
        "solusi": "Catat kode error yang muncul dan lakukan pemeriksaan sistem serta driver yang berkaitan."
    },
    "K35": {
        "nama": "Gangguan Restart Sistem",
        "penyebab": "Laptop mengalami restart otomatis yang mungkin berkaitan dengan kesalahan sistem atau ketidakstabilan perangkat keras.",
        "solusi": "Periksa riwayat error sistem dan suhu laptop. Lakukan pemeriksaan perangkat keras jika restart terus berulang."
    },
    "K36": {
        "nama": "Kegagalan Media Penyimpanan",
        "penyebab": "HDD atau SSD mungkin mengalami kerusakan sehingga tidak dapat terdeteksi oleh sistem.",
        "solusi": "Periksa status penyimpanan melalui BIOS. Jika terdeteksi, segera cadangkan data penting dan lakukan pemeriksaan kesehatan drive."
    },
    "K37": {
        "nama": "Gangguan Koneksi Penyimpanan",
        "penyebab": "Kabel, konektor, atau slot penyimpanan mungkin mengalami gangguan sehingga HDD atau SSD tidak terdeteksi.",
        "solusi": "Periksa koneksi penyimpanan dan pastikan perangkat terpasang dengan benar. Pemeriksaan internal sebaiknya dilakukan teknisi."
    },
    "K38": {
        "nama": "Gangguan Proses Booting",
        "penyebab": "Konfigurasi boot atau sistem operasi mungkin mengalami masalah sehingga laptop gagal menemukan perangkat untuk memulai sistem.",
        "solusi": "Periksa urutan boot di BIOS dan pastikan perangkat penyimpanan terdeteksi sebelum memperbaiki sistem operasi."
    }

}


# 4. BASIS ATURAN: IF-THEN

RULES = [
    {"id": "R01", "conditions": ["G01"], "conclusion": "K01"},
    {"id": "R02", "conditions": ["G02"], "conclusion": "K02"},
    {"id": "R03", "conditions": ["G03"], "conclusion": "K03"},
    {"id": "R04", "conditions": ["G02", "G07"], "conclusion": "K03"},
    {"id": "R05", "conditions": ["G04"], "conclusion": "K04"},
    {"id": "R06", "conditions": ["G08"], "conclusion": "K04"},
    {"id": "R07", "conditions": ["G05"], "conclusion": "K05"},
    {"id": "R08", "conditions": ["G10"], "conclusion": "K05"},
    {"id": "R09", "conditions": ["G06"], "conclusion": "K06"},
    {"id": "R10", "conditions": ["G09"], "conclusion": "K07"},
    {"id": "R11", "conditions": ["G07"], "conclusion": "K03"}
]


# 5. PEMETAAN KOMBINASI JAWABAN KONFIRMASI

CONFIRMATION_RULES = {
    "G01": {
        ("ya", "ya", "ya"): "K08",
        ("ya", "ya", "tidak"): "K08",
        ("ya", "tidak", "ya"): "K09",
        ("ya", "tidak", "tidak"): "K09",
        ("tidak", "ya", "ya"): "K10",
        ("tidak", "ya", "tidak"): "K10",
        ("tidak", "tidak", "ya"): "K11",
        ("tidak", "tidak", "tidak"): "K12"
    },

    "G02": {
        ("ya", "ya"): "K13",
        ("ya", "tidak"): "K14",
        ("tidak", "ya"): "K13",
        ("tidak", "tidak"): None
    },

    "G03": {
        ("ya", "ya"): "K15",
        ("ya", "tidak"): "K16",
        ("tidak", "ya"): "K17",
        ("tidak", "tidak"): None
    },

    "G04": {
        ("ya", "ya", "ya"): "K18",
        ("ya", "ya", "tidak"): "K19",
        ("ya", "tidak", "ya"): "K20",
        ("ya", "tidak", "tidak"): "K20",
        ("tidak", "ya", "ya"): "K21",
        ("tidak", "ya", "tidak"): "K21",
        ("tidak", "tidak", "ya"): None,
        ("tidak", "tidak", "tidak"): None
    },

    "G05": {
        ("ya", "ya"): "K22",
        ("ya", "tidak"): "K23",
        ("tidak", "ya"): "K24",
        ("tidak", "tidak"): None
    },

    "G06": {
        ("ya", "ya"): "K25",
        ("ya", "tidak"): "K26",
        ("tidak", "ya"): "K27",
        ("tidak", "tidak"): None
    },

    "G07": {
        ("ya", "ya"): "K28",
        ("ya", "tidak"): "K29",
        ("tidak", "ya"): "K30",
        ("tidak", "tidak"): None
    },

    "G08": {
        ("ya", "ya"): "K31",
        ("ya", "tidak"): "K32",
        ("tidak", "ya"): None,
        ("tidak", "tidak"): None
    },

    "G09": {
        ("ya", "ya"): "K33",
        ("ya", "tidak"): "K34",
        ("tidak", "ya"): "K35",
        ("tidak", "tidak"): None
    },

    "G10": {
        ("ya", "ya", "ya"): "K36",
        ("ya", "ya", "tidak"): "K36",
        ("ya", "tidak", "ya"): "K37",
        ("ya", "tidak", "tidak"): "K38",
        ("tidak", "ya", "ya"): "K36",
        ("tidak", "ya", "tidak"): "K37",
        ("tidak", "tidak", "ya"): "K38",
        ("tidak", "tidak", "tidak"): None
    }
}



# 5. PROSES INFERENSI FORWARD CHAINING


# 6. PROSES INFERENSI FORWARD CHAINING

def run_inference(user_symptoms, confirmation_answers=None):

    # NORMALISASI GEJALA
    user_symptoms = [
        symptom.strip().upper()
        for symptom in user_symptoms
    ]

    user_symptoms = list(dict.fromkeys(user_symptoms))

    unknown_symptoms = [
        symptom for symptom in user_symptoms
        if symptom not in SYMPTOMS
    ]

    if unknown_symptoms:
        return {
            "status": "invalid",
            "message": "Terdapat kode gejala yang tidak dikenal.",
            "unknown_symptoms": unknown_symptoms,
            "results": [],
            "fired_rules": [],
            "steps": []
        }

    # INISIALISASI
    fired_rules = []
    matched_diagnoses = {}
    steps = []

    confirmation_answers = confirmation_answers or {}
    handled_symptoms = set()

    # PROSES KONFIRMASI G01 - G10
    for symptom in user_symptoms:

        if symptom not in CONFIRMATION_RULES:
            continue

        jawaban = confirmation_answers.get(symptom, [])

        if not isinstance(jawaban, (list, tuple)):
            continue

        kombinasi = tuple(
            str(item).strip().lower()
            for item in jawaban
        )

        aturan = CONFIRMATION_RULES[symptom]

        # Periksa apakah jumlah dan isi jawaban sesuai
        if kombinasi not in aturan:
            continue

        # Gejala sudah diproses melalui konfirmasi
        handled_symptoms.add(symptom)

        diagnosis_code = aturan[kombinasi]

        rule_id = (
            f"RC-{symptom}-"
            + "".join("Y" if item == "ya" else "T" for item in kombinasi)
        )

        # Jika hasilnya belum terkonfirmasi
        if diagnosis_code is None:
            steps.append({
                "rule": rule_id,
                "conditions": [symptom],
                "conclusion": "Belum terkonfirmasi",
                "status": "Tidak aktif"
            })
            continue

        # Simpan hasil diagnosis
        if diagnosis_code not in matched_diagnoses:
            matched_diagnoses[diagnosis_code] = []

        matched_diagnoses[diagnosis_code].append(rule_id)
        fired_rules.append(rule_id)

        steps.append({
            "rule": rule_id,
            "conditions": [symptom],
            "conclusion": diagnosis_code,
            "status": "Aktif"
        })

    # PROSES FORWARD CHAINING RULES LAMA
    for rule in RULES:

        conditions = rule["conditions"]

        # Lewati aturan jika gejalanya sudah diproses
        # menggunakan pertanyaan konfirmasi
        if any(
            condition in handled_symptoms
            for condition in conditions
        ):
            continue

        if all(
            condition in user_symptoms
            for condition in conditions
        ):

            rule_id = rule["id"]
            conclusion = rule["conclusion"]

            fired_rules.append(rule_id)

            if conclusion not in matched_diagnoses:
                matched_diagnoses[conclusion] = []

            matched_diagnoses[conclusion].append(rule_id)

            steps.append({
                "rule": rule_id,
                "conditions": conditions,
                "conclusion": conclusion,
                "status": "Aktif"
            })

        else:
            steps.append({
                "rule": rule["id"],
                "conditions": conditions,
                "conclusion": rule["conclusion"],
                "status": "Tidak aktif"
            })

    # JIKA TIDAK ADA DIAGNOSIS
    if not matched_diagnoses:
        return {
            "status": "not_found",
            "message": (
                "Gejala belum dapat dipastikan berdasarkan "
                "jawaban konfirmasi yang diberikan. "
                "Silakan lakukan pemeriksaan lebih lanjut."
            ),
            "results": [],
            "fired_rules": fired_rules,
            "steps": steps
        }

    # MENYUSUN HASIL DIAGNOSIS
    results = []

    for diagnosis_code, active_rules in matched_diagnoses.items():

        diagnosis = DIAGNOSES[diagnosis_code]

        results.append({
            "kode": diagnosis_code,
            "nama": diagnosis["nama"],
            "penyebab": diagnosis["penyebab"],
            "solusi": diagnosis["solusi"],
            "rules": active_rules
        })

    return {
        "status": "success",
        "results": results,
        "fired_rules": fired_rules,
        "steps": steps
    }
