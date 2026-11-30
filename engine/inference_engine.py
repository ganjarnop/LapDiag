def run_inference(user_symptoms):
    user_symptoms = [s.strip() for s in user_symptoms]
    
    fired_rules = []
    matched_diagnoses = []
    
    rules = [
        {"id": "R01", "conditions": ["G01"], "conclusion": "K01"},
        {"id": "R02", "conditions": ["G02", "G03"], "conclusion": "K02"},
        {"id": "R03", "conditions": ["G03"], "conclusion": "K03"},
        {"id": "R04", "conditions": ["G04"], "conclusion": "K04"},
        {"id": "R05", "conditions": ["G05"], "conclusion": "K05"},
        {"id": "R06", "conditions": ["G06"], "conclusion": "K06"}
    ]
    
    diagnoses = {
        "K01": {
            "nama": "Kerusakan Power Supply / Adaptor / Baterai",
            "penyebab": "Adaptor charger rusak, kabel power putus, port DC-in longgar, atau baterai drop total.",
            "solusi": "Coba gunakan charger lain yang kompatibel, periksa kondisi kabel, atau ganti baterai."
        },
        "K02": {
            "nama": "Overheat Ekstrem (Kombinasi Mati Sendiri & Panas)",
            "penyebab": "Sirkulasi udara terhambat debu tebal pada kipas/heatsink, pasta termal mengering, atau thermal throttling.",
            "solusi": "Bersihkan komponen internal dari debu, ganti thermal paste CPU/GPU, dan gunakan cooling pad."
        },
        "K03": {
            "nama": "Sistem Pendingin Bermasalah (Overheat)",
            "penyebab": "Kipas pendingin (fan) mati atau berputar lambat, ventilasi udara tertutup kotoran/debu, atau laptop digunakan di atas permukaan yang empuk.",
            "solusi": "Bersihkan kipas pendingin secara berkala dan pastikan ventilasi tidak terhalang."
        },
        "K04": {
            "nama": "Kerusakan pada Layar atau RAM (No Display)",
            "penyebab": "Kabel fleksibel LCD longgar, kerusakan panel layar, atau modul RAM kotor sehingga gagal booting.",
            "solusi": "Coba hubungkan ke monitor eksternal atau bersihkan dan pasang ulang kepingan RAM."
        },
        "K05": {
            "nama": "Kinerja Sistem Lambat (Storage / Bottleneck)",
            "penyebab": "Harddisk (HDD) mengalami bad sector, penyimpanan penuh, atau terlalu banyak aplikasi background.",
            "solusi": "Upgrade penyimpanan dari HDD ke SSD, bersihkan file sampah, dan kurangi aplikasi startup."
        },
        "K06": {
            "nama": "Masalah Pengisian Daya (Charging Error)",
            "penyebab": "IC charger pada motherboard rusak, adaptor tidak sesuai, atau port charging kotor.",
            "solusi": "Periksa port charging atau bawa ke teknisi untuk pengecekan jalur daya motherboard."
        }
    }
    
    for rule in rules:
        conditions = rule.get('conditions', [])
        if conditions and all(cond in user_symptoms for cond in conditions):
            rule_id = rule.get('id')
            if rule_id not in fired_rules:
                fired_rules.append(rule_id)
            conclusion = rule.get('conclusion')
            if conclusion in diagnoses and conclusion not in matched_diagnoses:
                matched_diagnoses.append(conclusion)
            
    if matched_diagnoses:
        list_hasil = [diagnoses[code] for code in matched_diagnoses]
        return {
            'status': 'success',
            'results': list_hasil,
            'fired_rules': fired_rules
        }
    else:
        return {
            'status': 'not_found',
            'nama_kerusakan': 'Kerusakan Tidak Teridentifikasi',
            'penyebab': 'Kombinasi gejala yang dipilih belum mencukupi aturan dalam basis pengetahuan.',
            'solusi': 'Coba pilih kombinasi gejala lain yang sesuai dengan kondisi laptop Anda.',
            'fired_rules': []
        }