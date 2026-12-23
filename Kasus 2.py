
# ==========================================
# KASUS 2: NAIVE BAYES
# KLASIFIKASI TIFUS VS INFEKSI VIRUS
# ==========================================

# Menghitung nilai Prior
prior = {
    "Tifus": 60 / 200,
    "Virus": 140 / 200
}

# Data Likelihood berdasarkan gejala
likelihood = {
    "Tifus": {
        "demam_ya": 0.80,
        "lidah_ya": 0.70,
        "lidah_tidak": 0.30,
        "mual_ya": 0.60,
        "mual_tidak": 0.40
    },

    "Virus": {
        "demam_ya": 0.20,
        "lidah_ya": 0.10,
        "lidah_tidak": 0.90,
        "mual_ya": 0.50,
        "mual_tidak": 0.50
    }
}


def diagnosis_pasien(nama, gejala):

    # Menghitung skor awal berdasarkan Prior
    skor_tifus = prior["Tifus"]
    skor_virus = prior["Virus"]

    # Mengalikan Prior dengan Likelihood
    for item in gejala:
        skor_tifus *= likelihood["Tifus"][item]
        skor_virus *= likelihood["Virus"][item]

    # Menghitung Evidence
    evidence = skor_tifus + skor_virus

    # Menghitung Posterior
    posterior_tifus = skor_tifus / evidence
    posterior_virus = skor_virus / evidence

    # Menentukan diagnosis otomatis
    if posterior_tifus > posterior_virus:
        hasil = "Tifus"
    else:
        hasil = "Infeksi Virus"

    # Menampilkan hasil
    print("\n================================")
    print("HASIL", nama)
    print("================================")

    print(f"Skor Tifus: {skor_tifus:.6f}")
    print(f"Skor Virus: {skor_virus:.6f}")
    print(f"Evidence: {evidence:.6f}")

    print(f"Posterior Tifus: {posterior_tifus*100:.2f}%")
    print(f"Posterior Virus: {posterior_virus*100:.2f}%")

    print("Diagnosis akhir:", hasil)


# Pasien A
diagnosis_pasien(
    "PASIEN A",
    ["demam_ya", "lidah_tidak", "mual_ya"]
)

# Pasien B
diagnosis_pasien(
    "PASIEN B",
    ["demam_ya", "lidah_ya", "mual_tidak"]
)
